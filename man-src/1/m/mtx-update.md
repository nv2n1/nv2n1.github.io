---

title: "mtx-update(1)"
name: "mtx-update"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtx-update/"
description: "mtx-update – ConTeXt Minimals Updater"
---

<p>&nbsp;mtx-update &#8211; ConTeXt Minimals Updater </p>
<h2>SYNOPSIS</h2>
<p> <code>mtxrun --script update [</code> <i>OPTIONS &#8230;</i> <code>] [</code> <i>FILENAMES</i> <code>]</code></p>
<h2>DESCRIPTION</h2>
<p> <code>ConTeXt Minimals Updater</code></p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--platform=string</code></dt>
<dd> platform (windows, linux, linux-64, osx-intel, osx-ppc, linux-ppc)</dd>
<dt><code>--server=string</code></dt>
<dd> repository url (<a href="rsync://contextgarden.net)">rsync://contextgarden.net)</a></dd>
<dt><code>--module=string</code></dt>
<dd> repository url (minimals)</dd>
<dt><code>--repository=string</code></dt>
<dd> specify version (current, experimental)</dd>
<dt><code>--context=string</code></dt>
<dd> specify version (current, latest, beta, yyyy.mm.dd)</dd>
<dt><code>--rsync=string</code></dt>
<dd> rsync binary (rsync)</dd>
<dt><code>--texroot=string</code></dt>
<dd> installation directory (not guessed for the moment)</dd>
<dt><code>--engine=string</code></dt>
<dd> tex engine (luatex, pdftex, xetex)</dd>
<dt><code>--modules=string</code></dt>
<dd> extra modules (can be list or &#8216;all&#8217;)</dd>
<dt><code>--fonts=string</code></dt>
<dd> additional fonts (can be list or &#8216;all&#8217;)</dd>
<dt><code>--goodies=string</code></dt>
<dd> extra binaries (like scite and texworks)</dd>
<dt><code>--force</code></dt>
<dd> instead of a dryrun, do the real thing</dd>
<dt><code>--update</code></dt>
<dd> update minimal tree</dd>
<dt><code>--make</code></dt>
<dd> also make formats and generate file databases</dd>
<dt><code>--keep</code></dt>
<dd> don&#8217;t delete unused or obsolete files</dd>
<dt><code>--state</code></dt>
<dd> update tree using saved state</dd>
<dt><code>--cygwin</code></dt>
<dd> adapt drive specs to cygwin</dd>
<dt><code>--mingw</code></dt>
<dd> assume mingw binaries being used</dd>
<dt><code>--silent</code></dt>
<dd> less (or no) logging</dd></dl>
<h2>AUTHOR</h2>
<p> More information about ConTeXt and the tools that come with it can be found at: </p>
<p> <code>maillist:</code> ntg-context [at] ntg.nl / <a rel="nofollow" href="http://www.ntg.nl/mailman/listinfo/ntg-context">http://www.ntg.nl/mailman/listinfo/ntg-context</a> </p>
<p> <code>webpage:</code> <a rel="nofollow" href="http://www.pragma-ade.nl">http://www.pragma-ade.nl</a> / <a rel="nofollow" href="http://tex.aanhet.net">http://tex.aanhet.net</a> </p>
<p> <code>wiki:</code> <a rel="nofollow" href="http://contextgarden.net">http://contextgarden.net</a> </p>
