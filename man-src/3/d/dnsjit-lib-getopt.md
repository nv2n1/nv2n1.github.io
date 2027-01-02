---
title: "dnsjit.lib.getopt(3)"
name: "dnsjit-lib-getopt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-getopt/"
description: "dnsjit.lib.getopt – Parse and handle arguments"
---

<p>dnsjit.lib.getopt – Parse and handle arguments</p> <h2>SYNOPSIS</h2>
<pre><code>local getopt = require("dnsjit.lib.getopt").new({
{ "v", "verbose", 0, "Enable verbosity", "?+" },
{ nil, "host", "localhost", "Set host", "?" },
{ "p", nil, 53, "Set port", "?" },
})
local left = getopt:parse()
print("host", getopt:val("host"))
print("port", getopt:val("p"))</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;getopt long&quot; implementation to easily handle command line arguments and display usage. An option is the short name (one character), long name, default value (which also defines the type), help text and extensions. Options are by default required, see extensions to change this.</p>
<p>The Lua types allowed are <b>boolean</b>, <b>string</b>, <b>number</b>.</p>
<p>The extensions available are:</p>
<dl> 
<dt><b>?</b></dt> 
<dd>Make the option optional.</dd> 
<dt><b>*</b></dt> 
<dd>For string and number options this make it possible to specified it multiple times and all values will be returned in a table.</dd> 
<dt><b>+</b></dt> 
<dd>For number options this will act as an counter increaser, the value will be the default value + 1 for each time the option is given.</dd>
</dl>
<p>Option <i>-h</i> and <i>--help</i> are automatically added if the option <i>--help</i> is not already defined.</p> <h3>Attributes</h3>
<dl> 
<dt>left</dt> 
<dd>A table that contains the arguments left after parsing, same as returned by <i>parse()</i>.</dd> 
<dt>usage_desc</dt> 
<dd>A string that describes the usage of the program, if not set then the default will be &quot; <i>program [options...]</i> &quot;.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Getopt.new</b>(args)</dt> 
<dd>Create a new Getopt object. <i>args</i> is a table with tables that specifies the options available. Each entry is unpacked and sent to <b>Getopt:add()</b>.</dd> 
<dt><b>Getopt:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Getopt:add</b>(short, long, default, help, extensions)</dt> 
<dd>Add an option.</dd> 
<dt><b>Getopt:usage</b>()</dt> 
<dd>Print the usage.</dd> 
<dt><b>Getopt:parse</b>(args, startn)</dt> 
<dd>Parse the options. If <i>args</i> is not specified or nil then the global <b>arg</b> is used. If <i>startn</i> is given, it will start parsing arguments in the table from that position. The default position to start at is 2 for <i>dnsjit</i>, see <b>dnsjit.core</b>(3).</dd> 
<dt><b>Getopt:val</b>(name)</dt> 
<dd>Return the value of an option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
