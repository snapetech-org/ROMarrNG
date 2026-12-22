class Romarr < Formula
  include Language::Python::Virtualenv

  desc "*arr for games: request, find, verify and file games into your library"
  homepage "https://github.com/snapetech-org/ROMarrNG"
  url "https://github.com/snapetech-org/ROMarrNG/archive/refs/tags/v0.16.2.tar.gz"
  sha256 "1746ee770c6e1c9d525196f85b13c5da6e30f6ca31713210aaac338416e7e4c5"
  license "MIT"
  head "https://github.com/snapetech-org/ROMarrNG.git", branch: "main"

  depends_on "certifi"
  depends_on "cryptography"
  depends_on "python@3.14"

  on_linux do
    depends_on "libarchive"
  end

  resource "charset-normalizer" do
    url "https://files.pythonhosted.org/packages/33/1c/f41d4e74c28ab327ff3acd36053f7ea506c55872d7a90b0fa71aa3ab0c89/charset_normalizer-3.5.2.tar.gz"
    sha256 "39de2a259fc954455c57274dc94c79d5842774e1247a016aff30bc0efed0f4ef"
  end

  resource "idna" do
    url "https://files.pythonhosted.org/packages/f5/08/8eea9d4b8302028f3abb2c0813953f7aec26d33b7a8960ed760e65ff29fa/idna-3.20.tar.gz"
    sha256 "a7db850025b95ded1eae8a46181a1a6c56c92c96f0e2b005d9ff8dc0210cab44"
  end

  resource "requests" do
    url "https://files.pythonhosted.org/packages/ac/c3/e2a2b89f2d3e2179abd6d00ebd70bff6273f37fb3e0cc209f48b39d00cbf/requests-2.34.2.tar.gz"
    sha256 "f288924cae4e29463698d6d60bc6a4da69c89185ad1e0bcc4104f584e960b9ed"
  end

  resource "urllib3" do
    url "https://files.pythonhosted.org/packages/e3/05/b17359e1cefb4f909b5e40b1b90a496d987258916dbbf88e842c729f510e/urllib3-2.8.0.tar.gz"
    sha256 "63bf2ead4c879426ebf22ef2a781eeb4aa3b4ae798a0435506f8687fd5bb9b63"
  end

  resource "authlib" do
    url "https://files.pythonhosted.org/packages/fe/90/66bac4268b50e1c8add4ee9a3173aaf978d211c882db059feaa3cb3d7f3b/authlib-1.9.11.tar.gz"
    sha256 "be5949a75d1b6c561098f2d4c79bba58ccfd162efdf94848331378c75de99636"
  end

  resource "joserfc" do
    url "https://files.pythonhosted.org/packages/74/31/5c3f27e82c92a7bbe1f028033ff19e0251540395c9be244c01a50de42bdb/joserfc-1.8.0.tar.gz"
    sha256 "cbf03cb2c6db8cc5289f1ef8718842e53dba244b4c0de5fefa0c0eaee4bde8db"
  end

  resource "defusedxml" do
    url "https://files.pythonhosted.org/packages/0f/d5/c66da9b79e5bdb124974bfe172b4daf3c984ebd9c2a06e2b8a4dc7331c72/defusedxml-0.7.1.tar.gz"
    sha256 "1bb3032db185915b62d7c6209c5a8792be6a32ab2fedacc84e01b52c51aa3e69"
  end

  resource "pycryptodomex" do
    url "https://files.pythonhosted.org/packages/f3/c2/f5855412372e47d635599a97c00cfcf9fc40accac9436a11bf9ded19f859/pycryptodomex-3.24.2.tar.gz"
    sha256 "e4dbc29e2575365d15e272f769329106277649aea081e2119cf43d66950f8f8f"
  end

  def install
    venv = virtualenv_create(libexec, "python3.14")
    venv.pip_install resources
    libexec.install "romarr"
    (libexec/"romarr/_version.py").write "__version__ = \"#{version}\"\n"

    # Loopback by default: a fresh ROMarr is unclaimed until the first visitor
    # sets its password, so it must not appear on the LAN before that happens.
    # Settings are per user, so the service and a shell run share one state.
    extra_path = OS.linux? ? "#{formula_opt_bin("libarchive")}:" : ""
    (bin/"romarr").write <<~SH
      #!/bin/bash
      export PYTHONPATH="#{libexec}${PYTHONPATH:+:$PYTHONPATH}"
      export PATH="#{extra_path}$PATH"
      export ROMARR_HOST="${ROMARR_HOST:-127.0.0.1}"
      state="${XDG_DATA_HOME:-$HOME/.local/share}/romarr"
      [ "$(uname -s)" = "Darwin" ] && state="$HOME/Library/Application Support/ROMarr"
      export ROMARR_DATA="${ROMARR_DATA:-$state/romarr.json}"
      export ROM_HUB_HOME="${ROM_HUB_HOME:-$state/rom-hub}"
      # Never an inherited LIBRARY_PATH: on a Mac that is usually the linker's
      # search path (/opt/homebrew/lib), and ROMarr would file games into it.
      unset ROMM_LIBRARY
      export LIBRARY_PATH="${ROMARR_LIBRARY:-$HOME/Games/ROMs}"
      mkdir -p "$(dirname "$ROMARR_DATA")"
      exec "#{libexec}/bin/python" -m romarr "$@"
    SH
  end

  def caveats
    <<~EOS
      ROMarr listens on http://127.0.0.1:6868 and the first visit sets its password.
      To reach it from other machines, set ROMARR_HOST=0.0.0.0 after claiming it.
      Settings live in ~/Library/Application Support/ROMarr (macOS) or
      ~/.local/share/romarr (Linux); games are filed into ~/Games/ROMs unless
      ROMARR_LIBRARY is set on first start (later, change it in Settings).
    EOS
  end

  service do
    run opt_bin/"romarr"
    keep_alive true
    log_path var/"log/romarr.log"
    error_log_path var/"log/romarr.log"
  end

  test do
    port = free_port
    ENV["ROMARR_PORT"] = port.to_s
    ENV["ROMARR_DATA"] = (testpath/"romarr.json").to_s
    ENV["ROMARR_LIBRARY"] = (testpath/"roms").to_s
    pid = spawn bin/"romarr"
    begin
      health = ""
      30.times do
        sleep 1
        health = shell_output("curl -s http://127.0.0.1:#{port}/api/health")
        break if health.include?("ok")
      rescue Minitest::Assertion
        next
      end
      assert_match '"ok": true', health
      assert_path_exists testpath/"romarr.json"
    ensure
      Process.kill "TERM", pid
      Process.wait pid
    end
  end
end
