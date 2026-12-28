# What ROMarr needs before ROMarrNG can disappear

**Last checked: December 28, 2026.**

ROMarrNG is a fork of [ROMarr](https://github.com/BlizzHacker/romarr), which does the hard work of finding, checking, and
organizing games. The fork exists mainly so [SeerrNG](https://github.com/snapetech-org/seerrng) can use it as a game library:
search it, request from it, follow progress, and deliver files.

**This is one of the forks closest to retiring.** ROMarr already has more features
than ROMarrNG in several areas. What is missing is mostly the connection to
SeerrNG, and SeerrNG could also learn to use ROMarr's own connection.

## How this was checked

We compared ROMarrNG [`f6dd58c`](https://github.com/snapetech-org/ROMarrNG/commit/f6dd58cb179b) with ROMarr
[`b8e0617`](https://github.com/BlizzHacker/romarr/commit/b8e061722ba4) (December 27, 2026). We also ran the official ROMarr
1.32.0 container and connected SeerrNG's own client to it. We then opened a
ROMarrNG data folder with that same release. We did not download a real game.

## The gates

| What a replacement must provide                                                                | Does ROMarr have it?                                                                                                                                           |
| ---------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **SeerrNG can connect.** It answers a version check that says what it supports.                | **No.** SeerrNG's client failed with "not found". ROMarr answers at a different address and doesn't report a contract version.                                 |
| **Search and browse games from SeerrNG,** including DAT sets and platforms.                    | **No.** The catalog address returned "not found".                                                                                                              |
| **Request a game** using SeerrNG's own request number, without duplicates if it is sent twice. | **Yes.** We sent the same request twice and got one request back both times.                                                                                   |
| **Follow a request.** See its status and why it failed.                                        | **Yes.** It listed the request, its status, and the reason no release was found.                                                                               |
| **Retry or cancel a request.**                                                                 | **No.** There is no address to retry or cancel one of these requests.                                                                                          |
| **Deliver finished files** to the person who asked.                                            | **Partly.** It lists file paths for a finished request but cannot send the files through this connection.                                                      |
| **Check whether games are already in the library** in one lookup.                              | **No.** Not in this connection.                                                                                                                                |
| **A limited key** that only lets SeerrNG make requests.                                        | **No.** Scoped keys exist for signed-in accounts, but not for this connection.                                                                                 |
| **Find ROM patches from SeerrNG.**                                                             | **No.** No patch search.                                                                                                                                       |
| **Extra limits on plugins.** File access is restricted as well as system calls.                | **Partly.** Plugins run with system-call filtering. ROMarrNG also restricts which files they can reach.                                                        |
| **Encrypted backups you can download.**                                                        | **Partly.** Stored data and backups can be encrypted. There is no separate encrypted download.                                                                 |
| **A way to move over.**                                                                        | **Partly.** ROMarr 1.32.0 opened ROMarrNG 0.16.2's data. Settings and wanted games came across. The history of SeerrNG requests was dropped, so back up first. |

### What ROMarrNG is missing

A move would also bring features ROMarr has and ROMarrNG doesn't yet: bulk search,
JDownloader, Gopeed, and pyLoad downloads, multi-disc sets, folder covers, and more
emulator targets. ROMarrNG is based on ROMarr's December 14 code, and
ROMarr has added 128 commits since.

## Languages

ROMarrNG offers English and 35 other languages. ROMarr offers English and 24.

| December 28, 2026         | ROMarr | ROMarrNG |
| ------------------------- | ------ | -------- |
| English messages          | 929    | 924      |
| Languages besides English | 24     | 35       |
| German                    | 95%    | 98%      |
| Typical (median) language | 62%    | 100%      |
| Lowest                    | 59%    | 96%      |

A message counts as translated when it exists and differs from the English. The
second, larger set of interface labels (1,369 messages) covers 35 languages in
ROMarrNG and is not part of this table. The translations added on 2026-12-28 are
machine-drafted and not reviewed by native speakers. Parts of the interface, such
as the setup guide, are still English in every language.

## Keeping this page current

Check each gate against the parent's current code or release before changing its
answer, and update the date, revision, and language counts at the same time.
