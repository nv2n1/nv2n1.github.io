---

title: "secon(1)"
name: "secon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-secon/"
description: "secon – See an SELinux context, from a file, program or user input."
---

<p>secon – See an SELinux context, from a file, program or user input.</p> <h2>SYNOPSIS</h2>
<pre><code>secon [-hVurtscmPRfLp] [CONTEXT]
[--file] FILE
[--link] FILE
[--pid] PID</code></pre><h2>DESCRIPTION</h2>
<p>See a part of a context. The context is taken from a file, pid, user input or the context in which <b>secon</b> is originally executed.</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>shows the current version of secon</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>shows the usage information for secon</dd> 
<dt><b>-P</b>, <b>--prompt</b></dt> 
<dd>outputs data in a format suitable for a prompt</dd> 
<dt><b>-C</b>, <b>--color</b></dt> 
<dd>outputs data with the associated ANSI color codes (requires -P)</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>show the user of the security context</dd> 
<dt><b>-r</b>, <b>--role</b></dt> 
<dd>show the role of the security context</dd> 
<dt><b>-t</b>, <b>--type</b></dt> 
<dd>show the type of the security context</dd> 
<dt><b>-s</b>, <b>--sensitivity</b></dt> 
<dd>show the sensitivity level of the security context</dd> 
<dt><b>-c</b>, <b>--clearance</b></dt> 
<dd>show the clearance level of the security context</dd> 
<dt><b>-m</b>, <b>--mls-range</b></dt> 
<dd>show the sensitivity level and clearance, as a range, of the security context</dd> 
<dt><b>-R</b>, <b>--raw</b></dt> 
<dd>outputs the sensitivity level and clearance in an untranslated format.</dd> 
<dt><b>-f</b>, <b>--file</b></dt> 
<dd>gets the context from the specified file FILE</dd> 
<dt><b>-L</b>, <b>--link</b></dt> 
<dd>gets the context from the specified file FILE (doesn't follow symlinks)</dd> 
<dt><b>-p</b>, <b>--pid</b></dt> 
<dd>gets the context from the specified process PID</dd> 
<dt><b>--pid-exec</b></dt> 
<dd>gets the exec context from the specified process PID</dd> 
<dt><b>--pid-fs</b></dt> 
<dd>gets the fscreate context from the specified process PID</dd> 
<dt><b>--pid-key</b></dt> 
<dd>gets the key context from the specified process PID</dd> 
<dt><b>--current</b>, <b>--self</b></dt> 
<dd>gets the context from the current process</dd> 
<dt><b>--current-exec</b>, <b>--self-exec</b></dt> 
<dd>gets the exec context from the current process</dd> 
<dt><b>--current-fs</b>, <b>--self-fs</b></dt> 
<dd>gets the fscreate context from the current process</dd> 
<dt><b>--current-key</b>, <b>--self-key</b></dt> 
<dd>gets the key context from the current process</dd> 
<dt><b>--parent</b></dt> 
<dd>gets the context from the parent of the current process</dd> 
<dt><b>--parent-exec</b></dt> 
<dd>gets the exec context from the parent of the current process</dd> 
<dt><b>--parent-fs</b></dt> 
<dd>gets the fscreate context from the parent of the current process</dd> 
<dt><b>--parent-key</b></dt> 
<dd>gets the key context from the parent of the current process</dd>
</dl>
<p>Additional argument <i>CONTEXT</i> may be provided and will be used if no options have been specified to make <b>secon</b> get its context from another source. If that argument is <i>-</i> then the context will be read from stdin. <br/> If there is no argument, <b>secon</b> will try reading a context from stdin, if that is not a tty, otherwise <b>secon</b> will act as though <b>--self</b> had been passed.</p>
<p>If none of <b>--user</b>, <b>--role</b>, <b>--type</b>, <b>--level</b> or <b>--mls-range</b> is passed. Then all of them will be output.</p>
 <h2>EXAMPLE</h2>
<pre>Show SElinux context of the init process
# secon --pid 1
Parse the type portion of given security context
# secon -t system_u:object_r:httpd_sys_rw_content_t:s0
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chcon/">chcon</a></b>(1)</p> <h2>AUTHORS</h2>
<pre>James Antill (james.antill@redhat.com)</pre>
