---

title: "tv_check(1)"
name: "tv_check"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_check/"
description: "tv_check – Check TV guide listings"
---

<p>tv_check – Check TV guide listings</p> <h2>SYNOPSIS</h2>
<pre><code>tv_check --configure|--scan [other options]</code></pre><h2>DESCRIPTIONS</h2>
<p>tv_check is a Perl script that reads in a file with show information and checks it against a TV guide listing, reporting on upcoming episodes and alerting you to unexpected episodes or schedule changes.</p> <h2>OPTIONS</h2>
<p><b>--configure</b> Run configuration GUI. Either this option or --scan must be provided.</p>
<p><b>--season-reset</b> special --configure option to remove everything but the title to help new season setup. The idea is to keep everything a &quot;title-only&quot; search until seasons begin. Then you update the details including record device. *expirimental*</p>
<p><b>--scan</b> Scan TV listings. Either this option or --configure must be provided.</p>
<p><b>--myreplaytv=UNIT,USERNAME,PASSWORD</b> ** Feature removed ** This option used to auto-populate a config file based on myreplaytv.com.</p>
<p><b>--shows=FILE</b> Specify the name of XML shows file (default: shows.xml).</p>
<p><b>--guide=FILE</b>, <b>--listings=FILE</b> Specify the name of XML guide file (default: guide.xml).</p>
<p><b>--html</b> Generate output in HTML format.</p>
<p><b>--bluenew</b> Highlights new episodes in blue (helpful back when there was an off-season)</p>
<p><b>--output=FILE</b> Write to FILE rather than standard output</p>
<p><b>--help</b> Provide a usage/help listing.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Robert Eden; manpage by Kenneth J. Pronovici.</p>
