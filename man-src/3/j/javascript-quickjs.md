---
title: "JavaScript::QuickJS(3)"
name: "javascript-quickjs"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript-quickjs/"
description: "JavaScript::QuickJS – Run JavaScript via QuickJS <https://bellard.org/quickjs> in Perl"
---

<p>JavaScript::QuickJS – Run JavaScript via QuickJS &lt;https://bellard.org/quickjs&gt; in Perl</p> <h2>SYNOPSIS</h2>
<p>Quick and dirty …</p><pre><code>    my $val = JavaScript::QuickJS-&gt;new()-&gt;eval( q&lt;
        let foo = "bar";
        [ "The", "last", "value", "is", "returned." ];
    &gt; );</code></pre><p>… or load ES6 modules:</p><pre><code>    my $js = JavaScript::QuickJS-&gt;new()-&gt;helpers();
    $js-&gt;eval_module( q/
        import * as coolStuff from 'cool/stuff';
        for (const [key, value] of Object.entries(coolStuff)) {
            console.log(key, value);
        }
    / );</code></pre><h2>DESCRIPTION</h2>
<p>This library embeds Fabrice Bellard’s QuickJS &lt;https://bellard.org/quickjs&gt; engine into a Perl XS module. You can thus run JavaScript (ES2020 &lt;https://tc39.github.io/ecma262/&gt; specification) directly in your Perl programs.</p>
<p>This distribution includes all needed C code; unlike with most XS modules that interface with C libraries, you don’t need QuickJS pre-installed on your system.</p> <h2>METHODS</h2> <h3>$obj = <i>CLASS</i>-&gt;new( %CONFIG_OPTS )</h3>
<p>Instantiates <i>CLASS</i>. %CONFIG_OPTS have the same effect as in configure() below.</p> <h3>$obj = <i>OBJ</i>-&gt;configure( %OPTS )</h3>
<p>Tunes the QuickJS interpreter. Returns <i>OBJ</i>.</p>
<p>%OPTS are any of:</p>
<ul> <li>&quot;max_stack_size&quot;</li> <li>&quot;memory_limit&quot;</li> <li>&quot;gc_threshold&quot;</li>
</ul>
<p>For more information on these, see QuickJS itself.</p> <h3>$obj = <i>OBJ</i>-&gt;set_globals( NAME1 =&gt; VALUE1, .. )</h3>
<p>Sets 1 or more globals in <i>OBJ</i>. See below for details on type conversions from Perl to JavaScript.</p>
<p>Returns <i>OBJ</i>.</p> <h3>$obj = <i>OBJ</i>-&gt;<b>helpers()</b></h3>
<p>Defines QuickJS’s “helpers”, e.g., &quot;console.log&quot;.</p>
<p>Returns <i>OBJ</i>.</p> <h3>$obj = <i>OBJ</i>-&gt;<b>std()</b></h3>
<p>Enables QuickJS’s &quot;std&quot; module and creates a global of the same name that’s usable from both script and module modes.</p>
<p>This resembles &quot;qjs&quot;’s &quot;--std&quot; flag except that it <i>only</i> enables &quot;std&quot;, not &quot;os&quot;.</p>
<p>Returns <i>OBJ</i>.</p> <h3>$obj = <i>OBJ</i>-&gt;<b>os()</b></h3>
<p>Like std() but enables QuickJS’s &quot;os&quot; module instead of &quot;std&quot;.</p> <h3>$VALUE = <i>OBJ</i>-&gt;eval( $JS_CODE )</h3>
<p>Like running &quot;qjs -e '...'&quot;. Returns $JS_CODE’s last value; see below for details on type conversions from JavaScript to Perl.</p>
<p>Untrapped exceptions in JavaScript will be rethrown as Perl exceptions.</p>
<p>$JS_CODE is a <i>character</i> string.</p> <h3>$promise = <i>OBJ</i>-&gt;eval_module( $JS_CODE )</h3>
<p>Runs $JS_CODE as a module, which enables ES6 module syntax. Note that no values can be returned directly in this mode of execution.</p>
<p>Returns a promise that resolves once the module is loaded.</p> <h3>$obj = <i>OBJ</i>-&gt;<b>await()</b></h3>
<p>Blocks until all of <i>OBJ</i>’s pending work (if any) is complete.</p>
<p>For example, if you eval() some code that creates a promise, call this to wait for that promise to complete.</p>
<p>Returns <i>OBJ</i>.</p> <h3>$obj = <i>OBJ</i>-&gt;set_module_base( $PATH )</h3>
<p>Sets a base path (a byte string) for ES6 module imports.</p>
<p>Returns <i>OBJ</i>.</p> <h3>$obj = <i>OBJ</i>-&gt;<b>unset_module_base()</b></h3>
<p>Restores QuickJS’s default directory for ES6 module imports (as of this writing, it’s the process’s current directory).</p>
<p>Returns <i>OBJ</i>.</p> <h2>TYPE CONVERSION: JAVASCRIPT → PERL</h2>
<p>This module converts returned values from JavaScript thus:</p>
<ul> <li>JS string primitives become <i>character</i> strings in Perl.</li> <li>JS number &amp; boolean primitives become corresponding Perl values.</li> <li>JS null &amp; undefined become Perl undef.</li> <li>JS objects …</li>
</ul> <ul> <li>Arrays become Perl array references.</li> <li>“Plain” objects become Perl hash references.</li> <li>Function, RegExp, and Date objects become Perl JavaScript::QuickJS::Function, JavaScript::QuickJS::RegExp, and JavaScript::QuickJS::Date objects, respectively.</li> <li>Behaviour is <b>UNDEFINED</b> for other object types.</li>
</ul>  <h2>TYPE CONVERSION: PERL → JAVASCRIPT</h2>
<p>Generally speaking, it’s the inverse of JS → Perl:</p>
<ul> <li>Perl strings, numbers, &amp; booleans become corresponding JavaScript primitives. <p><b>IMPORTANT:</b> Perl versions before 5.36 don’t reliably distinguish “numeric strings” from “numbers”. If your perl predates 5.36, typecast accordingly to prevent your Perl “number” from becoming a JavaScript string. (Even in 5.36 and later it’s still a good idea.)</p> </li> <li>Perl undef becomes JS null.</li> <li>Unblessed array &amp; hash references become JavaScript arrays and “plain” objects.</li> <li>Types::Serialiser booleans become JavaScript booleans.</li> <li>Perl code references become JavaScript functions.</li> <li>Perl JavaScript::QuickJS::Function, JavaScript::QuickJS::RegExp, and JavaScript::QuickJS::Date objects become their original JavaScript objects.</li> <li>Anything else triggers an exception.</li>
</ul> <h2>MEMORY HANDLING NOTES</h2>
<p>If any instance of a class of this distribution is <b>DESTROY()</b>ed at Perl’s global destruction, we assume that this is a memory leak, and a warning is thrown. To prevent this, avoid circular references, and clean up all global instances.</p>
<p>Callbacks make that tricky. When you give a JavaScript function to Perl, that Perl object holds a reference to the QuickJS context. Only once that object is DESTROY()ed do we release that QuickJS context reference.</p>
<p>Consider the following:</p>

<pre>    my $return;
    $js-&gt;set_globals(  __return =&gt; sub { $return = shift; () } );
    $js-&gt;eval('__return( a =&gt; a )');
</pre>
<p>This sets $return to be a JavaScript::QuickJS::Function instance. That object holds a reference to $js. $js also stores &quot;__return()&quot;, which is a Perl code reference that closes around $return. Thus, we have a reference cycle: $return refers to $js, and $js refers to $return. Those two values will thus leak, and you’ll see a warning about it at Perl’s global destruction time.</p>
<p>To break the reference cycle, just do:</p>

<pre>    undef $return;
</pre>
<p>… once you’re done with that variable.</p>
<p>You <i>might</i> have thought you could instead do:</p>

<pre>    $js-&gt;set_globals( __return =&gt; undef )
</pre>
<p>… but that doesn’t work because $js holds a reference to all Perl code references it <b>ever</b> receives. This is because QuickJS, unlike Perl, doesn’t expose object destructors (DESTROY() in Perl), so there’s no good way to release that reference to the code reference.</p> <h2>CHARACTER ENCODING NOTES</h2>
<p>QuickJS (like all JS engines) assumes its strings are text. Since Perl can’t distinguish text from bytes, though, it’s possible to convert Perl byte strings to JavaScript strings. It often yields a reasonable result, but not always.</p>
<p>One place where this falls over, though, is ES6 modules. QuickJS, when it loads an ES6 module, decodes that module’s string literals to characters. Thus, if you pass in byte strings from Perl, QuickJS will treat your Perl byte strings’ code points as character code points, and when you combine those code points with those from your ES6 module you may get mangled output.</p>
<p>Another place that may create trouble is if your argument to eval() or eval_module() (above) contains JSON. Perl’s popular JSON encoders output byte strings by default, but as noted above, eval() and eval_module() need <i>character</i> strings. So either configure your JSON encoder to output characters, or decode JSON bytes to characters before calling eval()/eval_module().</p>
<p>For best results, <i>always</i> interact with QuickJS via <i>character</i> strings, and double-check that you’re doing it that way consistently.</p> <h2>NUMERIC PRECISION</h2>
<p>Note the following if you expect to deal with “large” numbers:</p>
<ul> <li>JavaScript’s numeric-precision limits apply. (cf. Number.MAX_SAFE_INTEGER &lt;https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER&gt;.)</li> <li>Perl’s stringification of numbers may be <i>less</i> precise than JavaScript’s storage of those numbers, or even than Perl’s own storage. For example, in Perl 5.34 &quot;print 1000000000000001.0&quot; prints 1e+15. <p>To counteract this loss of precision, add 0 to Perl’s numeric scalars (e.g., &quot;print 0 + 1000000000000001.0&quot;); this will encourage Perl to store numbers as integers when possible, which fixes this precision problem.</p> </li> <li>Long-double and quad-math perls may lose precision when converting numbers to/from JavaScript. To see if this affects your perl—which, if you’re unsure, it probably doesn’t—run &quot;perl -V&quot;, and see if that perl’s compile-time options mention long doubles or quad math.</li>
</ul> <h2>OS SUPPORT</h2>
<p>QuickJS supports Linux, macOS, and Windows natively, so these work without issue.</p>
<p>FreeBSD, OpenBSD, &amp; Cygwin work after a few patches that we apply when building this library. (Hopefully these will eventually merge into QuickJS.)</p> <h2>LIBATOMIC</h2>
<p>QuickJS uses C11 atomics. Most platforms implement that functionality in hardware, but others (e.g., arm32) don’t. To fill that void, we need to link to libatomic.</p>
<p>This library’s build logic detects whether libatomic is necessary and will only link to it if needed. If, for some reason, you need manual control over that linking, set &quot;JS_QUICKJS_LINK_LIBATOMIC&quot; in the environment to 1 or a falsy value.</p>
<p>If you don’t know what any of that means, you can probably ignore it.</p> <h2>SEE ALSO</h2>
<p>Other JavaScript modules on CPAN include:</p>
<ul> <li>JavaScript::Duktape::XS and JavaScript::Duktape make the Duktape &lt;https://duktape.org&gt; library available to Perl. They’re similar to this library, but Duktape itself (as of this writing) lacks support for several JavaScript constructs that QuickJS supports. (It’s also slower.)</li> <li>JavaScript::V8 and JavaScript::V8::XS expose Google’s V8 &lt;https://v8.dev&gt; library to Perl. Neither seems to support current V8 versions.</li> <li>JE is a pure-Perl (!) JavaScript engine.</li> <li>JavaScript and JavaScript::Lite expose Mozilla’s SpiderMonkey &lt;https://spidermonkey.dev/&gt; engine to Perl.</li>
</ul> <h2>LICENSE &amp; COPYRIGHT</h2>
<p>This library is copyright 2023 Gasper Software Consulting.</p>
<p>This library is licensed under the same terms as Perl itself. See perlartistic.</p>
<p>QuickJS is copyright Fabrice Bellard and Charlie Gordon. It is released under the MIT license &lt;https://opensource.org/licenses/MIT&gt;.</p>
