---

title: "rdmsr(1)"
name: "rdmsr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdmsr/"
description: "rdmsr – tool for reading CPU machine specific registers (MSR)"
---

<p> rdmsr &#8211; tool for reading CPU machine specific registers (MSR) </p>
<h2>SYNOPSIS</h2>
<p> <code>rdmsr [options] regno</code></p>
<h2>DESCRIPTION</h2>
<p> <code>rdmsr </code> is a tool used for reading a CPU&#8217;s machine specific registers (MSR).<br/>
 Note: if you&#8217;re running a Debian kernel, be sure that the msr.ko kernel module is loaded. &#8216;modprobe msr&#8217; should do the trick. Otherwise, you&#8217;ll get an error about <code>rdmsr</code> not being able to open files in /dev/cpu/&#8230;</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--help, -h</code></dt>
<dd> Print a list of available options</dd>
<dt><code>--version, -V</code></dt>
<dd> Print current version</dd>
<dt><code>--hexadecimal, -x</code></dt>
<dd> Display output in hexadecimal (lower case)</dd>
<dt><code>--capital-hex, -X</code></dt>
<dd> Display output in hexadecimal (upper case)</dd>
<dt><code>--decimal, -d</code></dt>
<dd> Display output in signed decimal</dd>
<dt><code>--unsigned, -u</code></dt>
<dd> Display output in unsigned decimal</dd>
<dt><code>--octal, -o</code></dt>
<dd> Display output in octal</dd>
<dt><code>--c-language, -c</code></dt>
<dd> Format output as a C language constant</dd>
<dt><code>--zero-pad, -0</code></dt>
<dd> Output leading zeroes</dd>
<dt><code>--zero-pad, -0</code></dt>
<dd> Output leading zeroes</dd>
<dt><code>--raw, -r</code></dt>
<dd> Output raw binary</dd>
<dt><code>--all, -a</code></dt>
<dd> All processors</dd>
<dt><code>--processor &lt;#&gt;, -p</code></dt>
<dd> Select processor number (default: 0)</dd>
<dt><code>--bitfield h:l, -f</code></dt>
<dd> Output bits [h:l] only</dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-wrmsr/">wrmsr</a>(1)</code></p>
<h2>AUTHOR</h2>
<p> <code>rdmsr </code> was written by Transmeta Corporation </p>
<p> This man page was contributed by Andres Salomon &lt;dilinger [at] debian.org&gt; for the Debian GNU/Linux system (but may be used by others). </p>
