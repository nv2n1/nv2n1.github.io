---

title: "dehtmldiff(1)"
name: "dehtmldiff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dehtmldiff/"
description: "dehtmldiff – get usable diff from an HTML page"
---

<p>dehtmldiff – get usable diff from an HTML page</p> <h2>SYNOPSIS</h2>
<p>dehtmldiff [file...]</p><p>dehtmldiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p><b>dehtmldiff</b> creates usable diff files from HTML pages. This is useful in the scenario where a patch has been posted to a mailing list viewable via a web page.</p>
<p>The corrected diff is sent to standard output. Note that you will probably need to use the <b>-l</b> option when applying the patch, in order to ignore any whitespace differences there may be.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of dehtmldiff.</p> <h2>LIMITATIONS</h2>
<p>The way this command works is fairly primitive; it boils down to some simple text replacements, followed by an <b>unwrapdiff</b> pass. As a result, all of the limitations that apply to <b>unwrapdiff</b> also apply to <b>dehtmldiff</b>.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>
