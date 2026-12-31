---

title: "flatpak-build-commit-from(1)"
name: "flatpak-build-commit-from"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-commit-from/"
description: "flatpak-build-commit-from – Create new commits based on existing one (possibly from another repository)"
---

<p>flatpak-build-commit-from – Create new commits based on existing one (possibly from another repository)</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-commit-from [OPTION...] DST-REPO DST-REF...</code></pre><h2>DESCRIPTION</h2>
<p>Creates new commits on the DST-REF branch in the DST-REPO, with the contents (and most of the metadata) taken from another branch, either from another repo, or from another branch in the same repository.</p>
<p>The collection ID set on DST-REPO (if set) will be used for the newly created commits.</p>
<p>This command is very useful when you want to maintain a branch with a clean history that has no unsigned or broken commits. For instance, you can import the head from a different repository from an automatic builder when you've verified that it worked. The new commit will have no parents or signatures from the autobuilder, and can be properly signed with the official key.</p>
<p>Any deltas that affect the original commit and that match parent commits in the destination repository are copied and rewritten for the new commit id.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--src-repo=SRC-REPO</b></p>
<p>The (local) repository to pull the source branch from. Defaults to the destination repository.</p>
<p><b>--src-ref=SRC-REF</b></p>
<p>The branch to use as the source for the new commit. Defaults to the same as the destination ref, which is useful only if a different source repo has been specified.</p>
<p><b>--extra-collection-id=COLLECTION-ID</b></p>
<p>Add an extra collection-ref binding for this collection, in addition to whatever would normally be added due to the destination repository collection id. This option can be used multiple times.</p>
<p><b>--subset=SUBSET</b></p>
<p>Mark the commit to be included in the named subset. This will cause the commit to be put in the named subset summary (in addition to the main one), allowing users to see only this subset instead of the whole repo.</p>
<p><b>--untrusted</b></p>
<p>The source repository is not trusted, all objects are copied (not hardlinked) and all checksums are verified.</p>
<p><b>-s</b>, <b>--subject=SUBJECT</b></p>
<p>One line subject for the commit message. If not specified, will be taken from the source commit.</p>
<p><b>-b</b>, <b>--body=BODY</b></p>
<p>Full description for the commit message. If not specified, will be taken from the source commit.</p>
<p><b>--update-appstream</b></p>
<p>Update the appstream branch after the build.</p>
<p><b>--no-update-summary</b></p>
<p>Don't update the summary file after the new commit is added. This means the repository will not be useful for serving over http until build-update-repo has been run. This is useful is you want to do multiple repo operations before finally updating the summary.</p>
<p><b>--force</b></p>
<p>Create new commit even if the content didn't change from the existing branch head.</p>
<p><b>--disable-fsync</b></p>
<p>Don't fsync when writing to the repository. This can result in data loss in exceptional situations, but can improve performance when working with temporary or test repositories.</p>
<p><b>--gpg-sign=KEYID</b></p>
<p>Sign the commit with this GPG key. This option can be used multiple times.</p>
<p><b>--gpg-homedir=PATH</b></p>
<p>GPG Homedir to use when looking for keyrings</p>
<p><b>--end-of-life=REASON</b></p>
<p>Mark build as end-of-life</p>
<p><b>--end-of-life-rebase=OLDID=NEWID</b></p>
<p>Mark new refs as end-of-life. Unlike <b>--end-of-life</b>, this one takes an ID that supersedes the current one. By the user's request, the application data may be preserved for the new application. Note, this is actually a prefix match, so if you say org.the.app=org.new.app, then something like org.the.app.Locale will be rebased to org.new.app.Locale.</p>
<p><b>--timestamp=TIMESTAMP</b></p>
<p>Override the timestamp of the commit. Use an ISO 8601 formatted date, or NOW for the current time</p>
<p><b>--disable-fsync</b></p>
<p>Don't fsync when writing to the repository. This can result in data loss in exceptional situations, but can improve performance when working with temporary or test repositories.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p>To revert a commit to the commit before:</p>
<p><b>$ flatpak build-commit-from --timestamp=NOW --src-ref=app/org.gnome.gedit/x86_64/master^ repo app/org.gnome.gedit/x86_64/master</b></p> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-init/">flatpak-build-init</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-sign/">flatpak-build-sign</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-update-repo/">flatpak-build-update-repo</a></b>(1)</p>
