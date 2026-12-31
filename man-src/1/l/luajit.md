---

title: "luajit(1)"
name: "luajit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luajit/"
description: "luajit – Just-In-Time Compiler for the Lua Language"
---

<p>luajit – Just-In-Time Compiler for the Lua Language <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>luajit [options]... [script [args]...]</code></pre><h2>WEB SITE</h2>
<p><i>https://luajit.org</i></p> <h2>DESCRIPTION</h2>
<p>This is the command-line program to run Lua programs with <b>LuaJIT</b>.</p>
<p><b>LuaJIT</b> is a just-in-time (JIT) compiler for the Lua language. The virtual machine (VM) is based on a fast interpreter combined with a trace compiler. It can significantly improve the performance of Lua programs.</p>
<p><b>LuaJIT</b> is API- and ABI-compatible with the VM of the standard Lua 5.1 interpreter. When embedding the VM into an application, the built library can be used as a drop-in replacement.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e </b><i>chunk</i></dt> 
<dd>Run the given chunk of Lua code.</dd> 
<dt><b>-l </b><i>library</i></dt> 
<dd>Load the named library, just like <b>require(&quot;</b><i>library</i><b>&quot;)</b>.</dd> 
<dt><b>-b </b><i>...</i></dt> 
<dd>Save or list bytecode. Run without arguments to get help on options.</dd> 
<dt><b>-j </b><i>command</i></dt> 
<dd>Perform LuaJIT control command (optional space after <b>-j</b>).</dd> 
<dt><b>-O</b><i>[opt]</i></dt> 
<dd>Control LuaJIT optimizations.</dd> 
<dt><b>-i</b></dt> 
<dd>Run in interactive mode.</dd> 
<dt><b>-v</b></dt> 
<dd>Show <b>LuaJIT</b> version.</dd> 
<dt><b>-E</b></dt> 
<dd>Ignore environment variables.</dd> 
<dt><b>--</b></dt> 
<dd>Stop processing options.</dd> 
<dt><b>-</b></dt> 
<dd>Read script from stdin instead.</dd>
</dl>
<p>After all options are processed, the given <i>script</i> is run. The arguments are passed in the global <i>arg</i> table.</p>
<p>Interactive mode is only entered, if no <i>script</i> and no <b>-e</b> option is given. Interactive mode can be left with EOF (<i>Ctrl-Z</i><b>).</b></p> <h2>EXAMPLES</h2>
<dl> 
<dt>luajit hello.lua world</dt> 
<dd> <p>Prints &quot;Hello world&quot;, assuming <i>hello.lua</i> contains: <br/> print(&quot;Hello&quot;, arg[1])</p> </dd> 
<dt>luajit -e &quot;local x=0; for i=1,1e9 do x=x+i end; print(x)&quot;</dt> 
<dd> <p>Calculates the sum of the numbers from 1 to 1000000000. <br/> And finishes in a reasonable amount of time, too.</p> </dd> 
<dt>luajit -jv -e &quot;for i=1,10 do for j=1,10 do for k=1,100 do end end end&quot;</dt> 
<dd> <p>Runs some nested loops and shows the resulting traces.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p><b>LuaJIT</b> is Copyright © 2005-2025 Mike Pall. <br/> <b>LuaJIT</b> is open source software, released under the MIT license.</p> <h2>SEE ALSO</h2>
<p>More details in the provided HTML docs or at: <i>https://luajit.org</i> <br/> More about the Lua language can be found at: <i>https://lua.org/docs.html</i></p>
<p><a href="/docs/linux/man/1-lua/">lua</a>(1)</p>
