---
title: "deb-janitor(1)"
name: "deb-janitor"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb-janitor/"
description: "deb-janitor – interact with the Debian Janitor service"
---

<p>deb-janitor – interact with the Debian Janitor service</p>
 <h2>SYNOPSIS</h2>
<dl> 
<dt><b>deb-janitor status CAMPAIGN SOURCE?</b></dt> 
 
<dt><b>deb-janitor diff CAMPAIGN SOURCE?</b></dt> 
 
<dt><b>deb-janitor schedule CAMPAIGN SOURCE?</b></dt> 
 
<dt><b>deb-janitor merge [--force] CAMPAIGN</b></dt> 
 
<dt><b>deb-janitor review CAMPAIGN [--source SOURCE] rejected|approved|reschedule COMMENT?</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>deb-janitor</b> is a command-line client for the Debian Janitor service, interacting with the API. It currently allows retrieving the diff for specific packages or scheduling new runs.</p>
<p><b>CAMPAIGN</b> is the name of one of the campaigns supported by the janitor. Common values include <i>lintian-fixes</i> and <i>multiarch-fixes</i>. See the homepage for a full list.</p>
<p><b>SOURCE</b> is the name of a source package. If no source package name is specified, the source name is retrieved from debian/changelog in the current directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Output more information</dd> 
<dt><b>--api-url</b></dt> 
<dd>Override the API endpoint to communicate with, rather than using the main Debian Janitor instance. E.g. --api-url=https://janitor.kali.org/api/.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre># Schedule a new run fixing lintian issues in the &quot;dulwich&quot; package:
$ deb-janitor schedule dulwich lintian-fixes
Scheduled. Estimated duration: 236.32s, queue position: 1 (wait time: 0.00)
# Retrieve the diff for fontmake
$ deb-janitor diff fontmake lintian-fixes
=== added file 'debian/upstream/metadata'
--- a/debian/upstream/metadata	1970-01-01 00:00:00 +0000
+++ b/debian/upstream/metadata	2020-11-28 11:58:34 +0000
@@ -0,0 +1,5 @@
+---
+Bug-Database: https://github.com/googlei18n/fontmake/issues
+Bug-Submit: https://github.com/googlei18n/fontmake/issues/new
+Repository: https://github.com/googlei18n/fontmake.git
+Repository-Browse: https://github.com/googlei18n/fontmake
# Leave a review for a package
$ deb-janitor review fontmake lintian-fixes rejected &quot;Some fonts are no longer installed&quot;
# Merge lintian-fixes for a package
$ debcheckout a56
$ cd a56
$ deb-janitor merge lintian-fixes
Adding debian-janitor remote
</pre>
 <h2>AUTHORS</h2>
<p><b>deb-janitor</b> and this manual page were written by Jelmer Vernooĳ &lt;jelmer@debian.org&gt;</p>
<p>Both are released under the GNU General Public License, version 3 or later.</p>
 <h2>SEE ALSO</h2>
<p><b>lintian-brush</b>(1)</p>
