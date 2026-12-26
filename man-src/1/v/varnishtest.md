---

title: "varnishtest(1)"
name: "varnishtest"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishtest/"
description: "varnishtest – Test program for Varnish"
---

<p>varnishtest - Test program for Varnish</p> <h2>SYNOPSIS</h2>
<pre><code>varnishtest [-hikLlqv] [-b size] [-D name=val] [-j jobs] [-n iter]
    [-t duration] file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>The varnishtest program is a script driven program used to test the Varnish Cache.</p>
<p>The varnishtest program, when started and given one or more script files, can create a number of threads representing backends, some threads representing clients, and a varnishd process. This is then used to simulate a transaction to provoke a specific behavior.</p>
<p>The following options are available:</p> <dl> 
<dt><b>-b</b><i> size</i></dt> 
<dd>Set internal buffer size (default: 1M)</dd>
</dl><p>-D name=val Define macro for use in scripts</p> <dl> 
<dt><b>-h</b></dt> 
<dd>Show help</dd> 
<dt><b>-i</b></dt> 
<dd>Set PATH and vmod_path to find varnish binaries in build tree</dd> 
<dt><b>-j</b><i> jobs</i></dt> 
<dd>Run this many tests in parallel</dd> 
<dt><b>-k</b></dt> 
<dd>Continue on test failure</dd> 
<dt><b>-L</b></dt> 
<dd>Always leave temporary vtc.*</dd> 
<dt><b>-l</b></dt> 
<dd>Leave temporary vtc.* if test fails</dd> 
<dt><b>-n</b><i> iterations</i></dt> 
<dd>Run tests this many times</dd>
</dl><p>-p name=val Pass parameters to all varnishd command lines</p> <dl> 
<dt><b>-q</b></dt> 
<dd>Quiet mode: report only failures</dd> 
<dt><b>-t</b><i> duration</i></dt> 
<dd>Time tests out after this long (default: 60s)</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode: always report test log</dd>
</dl><p>file File to use as a script</p>
<p>If <i>TMPDIR</i> is set in the environment, varnishtest creates temporary <i>vtc.*</i> directories for each test in <i>$TMPDIR</i>, otherwise in <i>/tmp</i>.</p> <h2>SCRIPTS</h2>
<p>The vtc syntax is documented at length in <i>vtc(7)</i>. Should you want more examples than the one below, you can have a look at the Varnish source code repository, under <i>bin/varnishtest/tests/</i>, where all the regression tests for Varnish are kept.</p>
<p>An example:</p> 
<pre>varnishtest &quot;#1029&quot;
server s1 {
        rxreq
        expect req.url == &quot;/bar&quot;
        txresp -gzipbody {[bar]}
        rxreq
        expect req.url == &quot;/foo&quot;
        txresp -body {&lt;h1&gt;FOO&lt;esi:include src=&quot;/bar&quot;/&gt;BARF&lt;/h1&gt;}
} -start
varnish v1 -vcl+backend {
        sub vcl_backend_response {
                set beresp.do_esi = true;
                if (bereq.url == &quot;/foo&quot;) {
                        set beresp.ttl = 0s;
                } else {
                        set beresp.ttl = 10m;
                }
        }
} -start
client c1 {
        txreq -url &quot;/bar&quot; -hdr &quot;Accept-Encoding: gzip&quot;
        rxresp
        gunzip
        expect resp.bodylen == 5
        txreq -url &quot;/foo&quot; -hdr &quot;Accept-Encoding: gzip&quot;
        rxresp
        expect resp.bodylen == 21
} -run
</pre>
<p>When run, the above script will simulate a server (s1) that expects two different requests. It will start a Varnish server (v1) and add the backend definition to the VCL specified (-vcl+backend). Finally it starts the c1-client, which is a single client sending two requests.</p> <h2>TESTING A BUILD TREE</h2>
<p>Whether you are building a VMOD or trying to use one that you freshly built, you can tell <b>varnishtest</b> to pass a <i>vmod_path</i> to <b>varnishd</b> instances started using the <b>varnish -start</b> command in your test case:</p> 
<pre>varnishtest -p vmod_path=... /path/to/*.vtc
</pre>
<p>This way you can use the same test cases on both installed and built VMODs:</p> 
<pre>server s1 {...} -start
varnish v1 -vcl+backend {
    import wossname;
    ...
} -start
...
</pre>
<p>You are not limited to the <i>vmod_path</i> and can pass any parameter, allowing you to run a build matrix without changing the test suite. You can achieve the same with macros, but then they need to be defined on each run.</p>
<p>You can see the actual <b>varnishd</b> command lines in test outputs, they look roughly like this:</p> 
<pre>exec varnishd [varnishtest -p params] [testing params] [vtc -arg params]
</pre>
<p>Parameters you define with <b>varnishtest -p</b> may be overridden by parameters needed by <b>varnishtest</b> to run properly, and they may in turn be overridden by parameters set in test scripts.</p>
<p>There's also a special mode in which <b>varnishtest</b> builds itself a PATH and a <i>vmod_path</i> in order to find Varnish binaries (programs and VMODs) in the build tree surrounding the <b>varnishtest</b> binary. This is meant for testing of Varnish under development and will disregard your <i>vmod_path</i> if you set one.</p>
<p>If you need to test your VMOD against a Varnish build tree, you must install it first, in a temp directory for instance. With information provided by the installation's <i><a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1)</i> you can build a proper PATH in order to access Varnish programs, and a <i>vmod_path</i> to access both your VMOD and the built-in VMODs:</p> 
<pre>export PKG_CONFIG_PATH=/path/to/install/lib/pkgconfig
BINDIR=&quot;$(pkg-config --variable=bindir varnishapi)&quot;
SBINDIR=&quot;$(pkg-config --variable=sbindir varnishapi)&quot;
PATH=&quot;SBINDIR:BINDIR:$PATH&quot;
VMODDIR=&quot;$(pkg-config --variable=vmoddir varnishapi)&quot;
VMOD_PATH=&quot;/path/to/your/vmod/build/dir:$VMODDIR&quot;
varnishtest -p vmod_path=&quot;$VMOD_PATH&quot; ...
</pre>
<h2>SEE ALSO</h2> <ul> <li>varnishtest source code repository with tests</li> <li><i><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishstat/">varnishstat</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li> <li><i>vtc(7)</i></li> <li><i>vmod_vtc(3)</i></li>
</ul><h2>HISTORY</h2>
<p>The varnishtest program was developed by Poul-Henning Kamp &lt;&lt;phk@phk.freebsd.dk&gt;&gt; in cooperation with Varnish Software AS. This manual page was originally written by Stig Sandbeck Mathisen &lt;&lt;ssm@linpro.no&gt;&gt; and updated by Kristian Lyngstøl &lt;&lt;kristian@varnish-cache.org&gt;&gt;.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same licence as Varnish itself. See LICENCE for details.</p> <dl> 
<dt>•</dt> 
<dd>Copyright (c) 2007-2016 Varnish Software AS</dd>
</dl>
