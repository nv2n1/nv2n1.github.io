---
title: "dnsjit(1)"
name: "dnsjit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsjit/"
description: "dnsjit – DNS engine based around LuaJIT for capturing, parsing, replaying and statistics gathering"
---

<p>dnsjit – DNS engine based around LuaJIT for capturing, parsing, replaying and statistics gathering</p> <h2>SYNOPSIS</h2>
<h3>Run a Lua script</h3><p>dnsjit file.lua ...</p><h3>Shebang-style</h3><p>#!/usr/bin/env dnsjit ...</p><h2>DESCRIPTION</h2>
<p><b>dnsjit</b> is a combination of parts taken from <b>dsc</b>, <b>dnscap</b>, <b>drool,</b> and put together around Lua to create a script-based engine for easy capturing, parsing and statistics gathering of DNS message while also providing facilities for replaying DNS traffic.</p>
<p>One of the core functionality that <b>dnsjit</b> brings is to tie together C and Lua modules through a receiver/receive interface. This allows creation of custom chains of functionality to meet various requirements. Another core functionality is the ability to parse and process DNS messages even if the messages are non-compliant with the DNS standards.</p>
<p><b>NOTE</b> current implementation is <i>ALPHA</i> which means functionality are not set and may be changed or removed.</p> <h2>MODULE CATEGORIES</h2>
<p>The following Lua module categories exists:</p>
<dl> 
<dt><b>dnsjit.core</b></dt> 
<dd>Core modules for handling things like logging, DNS messages and receiver/receive functionality.</dd> 
<dt><b>dnsjit.lib</b></dt> 
<dd>Various Lua libraries or C library bindings.</dd> 
<dt><b>dnsjit.input</b></dt> 
<dd>Input modules used to read DNS messages in various ways.</dd> 
<dt><b>dnsjit.filter</b></dt> 
<dd>Filter modules to process or manipulate DNS messages.</dd> 
<dt><b>dnsjit.output</b></dt> 
<dd>Output modules used to display DNS message, export to various formats or replay them against other targets.</dd>
</dl>
<p>See each category's man-page for more information.</p> <h2>LUA GLOBALS</h2>
<p>The following Lua global variables are defined:</p>
<dl> 
<dt><b>DNSJIT_VERSION</b></dt> 
<dd>A string with the full version.</dd> 
<dt><b>DNSJIT_MAJOR_VERSION</b></dt> 
<dd>An integer with the major version number.</dd> 
<dt><b>DNSJIT_MINOR_VERSION</b></dt> 
<dd>An integer with the minor version number.</dd> 
<dt><b>DNSJIT_PATCH_VERSION</b></dt> 
<dd>An integer with the patch version number.</dd> 
<dt><b>DNSJIT_BUGREPORT</b></dt> 
<dd>A string with the email address to file bug reports to.</dd> 
<dt><b>DNSJIT_URL</b></dt> 
<dd>A string with the URL to the repository issue tracker, preferred place to file bug reports.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Following example display the DNS ID found in queries.</p>
<p> <br/> local input = require(&quot;dnsjit.input.pcapthread&quot;).new() <br/> local output = require(&quot;dnsjit.filter.lua&quot;).new()</p>
<p> <br/> output:func(function(filter, object) <br/> local packet = object:cast() <br/> local dns = require(&quot;dnsjit.core.object.dns&quot;).new(packet) <br/> dns:parse() <br/> print(dns.id) <br/> end)</p>
<p> <br/> input:open_offline(&quot;file.pcap&quot;) <br/> input:only_queries(true) <br/> input:receiver(output) <br/> input:run()</p>
<p>See more examples in the <i>examples</i> directory.</p> <h2>SEE ALSO</h2>
<p><b>dnsjit.core</b>(3), <b>dnsjit.lib</b>(3), <b>dnsjit.input</b>(3), <b>dnsjit.filter</b>(3), <b>dnsjit.output</b>(3)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
