---

title: "secon(1)"
name: "secon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-secon/"
description: "secon – See an SELinux context, from a file, program or user input."
---

<p> secon &#8211; See an SELinux context, from a file, program or user input.</p>
<h2>SYNOPSIS</h2>
<p> <code>secon</code> [<code>-hVurtscmPRfLp</code>] [<i>CONTEXT</i>]<br/>
 [<code>--file</code>] <i>FILE</i><br/>
 [<code>--link</code>] <i>FILE</i><br/>
 [<code>--pid</code>] <i>PID</i></p>
<h2>DESCRIPTION</h2>
<p> See a part of a context. The context is taken from a file, pid, user input or the context in which <code>secon</code> is originally executed.</p>
<dl>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> shows the current version of secon</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> shows the usage information for secon</dd>
<dt><code>-P</code>, <code>--prompt</code></dt>
<dd> outputs data in a format suitable for a prompt</dd>
<dt><code>-C</code>, <code>--color</code></dt>
<dd> outputs data with the associated ANSI color codes (requires -P)</dd>
<dt><code>-u</code>, <code>--user</code></dt>
<dd> show the user of the security context</dd>
<dt><code>-r</code>, <code>--role</code></dt>
<dd> show the role of the security context</dd>
<dt><code>-t</code>, <code>--type</code></dt>
<dd> show the type of the security context</dd>
<dt><code>-s</code>, <code>--sensitivity</code></dt>
<dd> show the sensitivity level of the security context</dd>
<dt><code>-c</code>, <code>--clearance</code></dt>
<dd> show the clearance level of the security context</dd>
<dt><code>-m</code>, <code>--mls-range</code></dt>
<dd> show the sensitivity level and clearance, as a range, of the security context</dd>
<dt><code>-R</code>, <code>--raw</code></dt>
<dd> outputs the sensitivity level and clearance in an untranslated format.</dd>
<dt><code>-f</code>, <code>--file</code></dt>
<dd> gets the context from the specified file FILE</dd>
<dt><code>-L</code>, <code>--link</code></dt>
<dd> gets the context from the specified file FILE (doesn&#8217;t follow symlinks)</dd>
<dt><code>-p</code>, <code>--pid</code></dt>
<dd> gets the context from the specified process PID</dd>
<dt><code>--pid-exec</code></dt>
<dd> gets the exec context from the specified process PID</dd>
<dt><code>--pid-fs</code></dt>
<dd> gets the fscreate context from the specified process PID</dd>
<dt><code>--pid-key</code></dt>
<dd> gets the key context from the specified process PID</dd>
<dt><code>--current</code>, <code>--self</code></dt>
<dd> gets the context from the current process</dd>
<dt><code>--current-exec</code>, <code>--self-exec</code></dt>
<dd> gets the exec context from the current process</dd>
<dt><code>--current-fs</code>, <code>--self-fs</code></dt>
<dd> gets the fscreate context from the current process</dd>
<dt><code>--current-key</code>, <code>--self-key</code></dt>
<dd> gets the key context from the current process</dd>
<dt><code>--parent</code></dt>
<dd> gets the context from the parent of the current process</dd>
<dt><code>--parent-exec</code></dt>
<dd> gets the exec context from the parent of the current process</dd>
<dt><code>--parent-fs</code></dt>
<dd> gets the fscreate context from the parent of the current process</dd>
<dt><code>--parent-key</code></dt>
<dd> gets the key context from the parent of the current process</dd></dl>
<p> Additional argument <i>CONTEXT</i> may be provided and will be used if no options have been specified to make <code>secon</code> get its context from another source. If that argument is <i>&#8211;</i> then the context will be read from stdin.<br/>
 If there is no argument, <code>secon</code> will try reading a context from stdin, if that is not a tty, otherwise <code>secon</code> will act as though <code>--self</code> had been passed. </p>
<p> If none of <code>--user</code>, <code>--role</code>, <code>--type</code>, <code>--level</code> or <code>--mls-range</code> is passed. Then all of them will be output. </p>
<h2>SEE ALSO</h2>
<p> <code>chcon</code> (1)</p>
<h2>AUTHORS</h2>
<pre>
James Antill (james.antill [at] redhat.com) 
</pre>
