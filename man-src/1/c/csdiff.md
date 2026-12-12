---

title: "csdiff(1)"
name: "csdiff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csdiff/"
description: "csdiff – manual page for csdiff 1.3.2"
---

<p> csdiff &#8211; manual page for csdiff 1.3.2</p>
<h2>SYNOPSIS</h2>
<p> <code>csdiff</code> [<i>options</i>] <i>old.err new.err, where options are:</i></p>
<h2>DESCRIPTION</h2>
<dl>
<dt><code>-x</code> [ <code>--fixed</code> ]</dt>
<dd> print fixed defects (just swaps the arguments)</dd>
<dt><code>-z</code> [ <code>--ignore-path</code> ]</dt>
<dd> ignore directory structure when matching</dd>
<dt><code>-i</code> [ <code>--show-internal</code> ]</dt>
<dd> include internal warnings in the output</dd>
<dt><code>-q</code> [ <code>--quiet</code> ]</dt>
<dd> do not report any parsing errors</dd>
<dt><code>-c</code> [ <code>--coverity-output</code> ]</dt>
<dd> write the result in Coverity format</dd>
<dt><code>-j</code> [ <code>--json-output</code> ]</dt>
<dd> write the result in JSON format</dd>
<dt><code>-s</code> [ <code>--file-rename</code> ] arg</dt>
<dd> account the file base-name change, [OLD,NEW] (*testing*)</dd>
<dt><code>--color</code></dt>
<dd> use colorized console output (default if connected to a terminal)</dd>
<dt><code>--no-color</code></dt>
<dd> do not use colorized console output</dd>
<dt><code>--help</code></dt>
<dd> produce help message</dd>
<dt><code>--version</code></dt>
<dd> print version </dd>
</dl>
