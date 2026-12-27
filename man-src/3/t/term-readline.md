---
title: "Term::ReadLine(3)"
name: "term-readline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline/"
description: "Term::ReadLine – Perl interface to various \"readline\" packages. If no real package is found, substitutes stubs instead of basic functions."
---

<p>Term::ReadLine – Perl interface to various &quot;readline&quot; packages. If no real package is found, substitutes stubs instead of basic functions.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Term::ReadLine;
  my $term = Term::ReadLine-&gt;new('Simple Perl calc');
  my $prompt = "Enter your arithmetic expression: ";
  my $OUT = $term-&gt;OUT || \*STDOUT;
  while ( defined ($_ = $term-&gt;readline($prompt)) ) {
    my $res = eval($_);
    warn $@ if $@;
    print $OUT $res, "\n" unless $@;
    $term-&gt;addhistory($_) if /\S/;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This package is just a front end to some other packages. It's a stub to set up a common interface to the various ReadLine implementations found on CPAN (under the &quot;Term::ReadLine::*&quot; namespace).</p> <h2>Minimal set of supported functions</h2>
<p>All the supported functions should be called as methods, i.e., either as</p>

<pre>  $term = Term::ReadLine-&gt;new('name');
</pre>
<p>or as</p>

<pre>  $term-&gt;addhistory('row');
</pre>
<p>where $term is a return value of Term::ReadLine-&gt;<b>new()</b>.</p>
<dl> 
<dt>&quot;ReadLine&quot;</dt> 
<dd>returns the actual package that executes the commands. Among possible values are &quot;Term::ReadLine::Gnu&quot;, &quot;Term::ReadLine::Perl&quot;, &quot;Term::ReadLine::Stub&quot;.</dd> 
<dt>&quot;new&quot;</dt> 
<dd>returns the handle for subsequent calls to following functions. Argument is the name of the application. Optionally can be followed by two arguments for &quot;IN&quot; and &quot;OUT&quot; filehandles. These arguments should be globs.</dd> 
<dt>&quot;readline&quot;</dt> 
<dd>gets an input line, <i>possibly</i> with actual &quot;readline&quot; support. Trailing newline is removed. Returns &quot;undef&quot; on &quot;EOF&quot;.</dd> 
<dt>&quot;addhistory&quot;</dt> 
<dd>adds the line to the history of input, from where it can be used if the actual &quot;readline&quot; is present.</dd> 
<dt>&quot;IN&quot;, &quot;OUT&quot;</dt> 
<dd>return the filehandles for input and output or &quot;undef&quot; if &quot;readline&quot; input and output cannot be used for Perl.</dd> 
<dt>&quot;MinLine&quot;</dt> 
<dd>If argument is specified, it is an advice on minimal size of line to be included into history. &quot;undef&quot; means do not include anything into history. Returns the old value.</dd> 
<dt>&quot;findConsole&quot;</dt> 
<dd>returns an array with two strings that give most appropriate names for files for input and output using conventions &quot;&lt;$in&quot;, &quot;&gt;out&quot;. <p>The strings returned may not be useful for 3-argument <b>open()</b>.</p> </dd> 
<dt>Attribs</dt> 
<dd>returns a reference to a hash which describes internal configuration of the package. Names of keys in this hash conform to standard conventions with the leading &quot;rl_&quot; stripped.</dd> 
<dt>&quot;Features&quot;</dt> 
<dd>Returns a reference to a hash with keys being features present in current implementation. Several optional features are used in the minimal interface: &quot;appname&quot; should be present if the first argument to &quot;new&quot; is recognized, and &quot;minline&quot; should be present if &quot;MinLine&quot; method is not dummy. &quot;autohistory&quot; should be present if lines are put into history automatically (maybe subject to &quot;MinLine&quot;), and &quot;addhistory&quot; if &quot;addhistory&quot; method is not dummy. <p>If &quot;Features&quot; method reports a feature &quot;attribs&quot; as present, the method &quot;Attribs&quot; is not dummy.</p> </dd>
</dl> <h2>Additional supported functions</h2>
<p>Actually &quot;Term::ReadLine&quot; can use some other package, that will support a richer set of commands.</p>
<p>All these commands are callable via method interface and have names which conform to standard conventions with the leading &quot;rl_&quot; stripped.</p>
<p>The stub package included with the perl distribution allows some additional methods:</p>
<dl> 
<dt>&quot;tkRunning&quot;</dt> 
<dd>makes Tk event loop run when waiting for user input (i.e., during &quot;readline&quot; method).</dd> 
<dt>&quot;event_loop&quot;</dt> 
<dd>Registers call-backs to wait for user input (i.e., during &quot;readline&quot; method). This supersedes tkRunning. <p>The first call-back registered is the call back for waiting. It is expected that the callback will call the current event loop until there is something waiting to get on the input filehandle. The parameter passed in is the return value of the second call back.</p> <p>The second call-back registered is the call back for registration. The input filehandle (often STDIN, but not necessarily) will be passed in.</p> <p>For example, with AnyEvent:</p>  <pre>  $term-&gt;event_loop(sub {
    my $data = shift;
    $data-&gt;[1] = AE::cv();
    $data-&gt;[1]-&gt;recv();
  }, sub {
    my $fh = shift;
    my $data = [];
    $data-&gt;[0] = AE::io($fh, 0, sub { $data-&gt;[1]-&gt;send() });
    $data;
  });
    </pre> <p>The second call-back is optional if the call back is registered prior to the call to $term-&gt;readline.</p> <p>Deregistration is done in this case by calling event_loop with &quot;undef&quot; as its parameter:</p>  <pre>    $term-&gt;event_loop(undef);
    </pre> <p>This will cause the data array ref to be removed, allowing normal garbage collection to clean it up. With AnyEvent, that will cause $data-&gt;[0] to be cleaned up, and AnyEvent will automatically cancel the watcher at that time. If another loop requires more than that to clean up a file watcher, that will be up to the caller to handle.</p> </dd> 
<dt>&quot;ornaments&quot;</dt> 
<dd>makes the command line stand out by using termcap data. The argument to &quot;ornaments&quot; should be 0, 1, or a string of a form &quot;aa,bb,cc,dd&quot;. Four components of this string should be names of <i>terminal capacities</i>, first two will be issued to make the prompt standout, last two to make the input line standout.</dd> 
<dt>&quot;newTTY&quot;</dt> 
<dd>takes two arguments which are input filehandle and output filehandle. Switches to use these filehandles.</dd>
</dl>
<p>One can check whether the currently loaded ReadLine package supports these methods by checking for corresponding &quot;Features&quot;.</p> <h2>EXPORTS</h2>
<p>None</p> <h2>ENVIRONMENT</h2>
<p>The environment variable &quot;PERL_RL&quot; governs which ReadLine clone is loaded. If the value is false, a dummy interface is used. If the value is true, it should be tail of the name of the package to use, such as &quot;Perl&quot; or &quot;Gnu&quot;.</p>
<p>As a special case, if the value of this variable is space-separated, the tail might be used to disable the ornaments by setting the tail to be &quot;o=0&quot; or &quot;ornaments=0&quot;. The head should be as described above, say</p>
<p>If the variable is not set, or if the head of space-separated list is empty, the best available package is loaded.</p>

<pre>  export &quot;PERL_RL=Perl o=0&quot; # Use Perl ReadLine sans ornaments
  export &quot;PERL_RL= o=0&quot;     # Use best available ReadLine sans ornaments
</pre>
<p>(Note that processing of &quot;PERL_RL&quot; for ornaments is in the discretion of the particular used &quot;Term::ReadLine::*&quot; package).</p>
