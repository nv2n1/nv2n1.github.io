---
title: "IO::Capture(3)"
name: "io-capture"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-capture/"
description: "\"IO::Capture\" – Abstract Base Class to build modules to capture output."
---

<p>&quot;IO::Capture&quot; – Abstract Base Class to build modules to capture output.</p> <h2>DESCRIPTION</h2>
<p>The &quot;IO::Capture&quot; Module defines an abstract base class that can be used to build modules that capture output being sent on a filehandle such as STDOUT or STDERR.</p>
<p>Several modules that come with the distribution do just that. I.e., Capture STDOUT and STDERR. Also see James Keenan's &quot;IO::Capture::Stdout::Extended&quot; on CPAN.</p>
<p>See IO::Capture::Overview for a discussion of these modules and examples of how to build a module to sub-class from &quot;IO::Capture&quot; yourself. If after reading the overview, you would like to build a class from &quot;IO::Capture&quot;, look here for details on the internals.</p> <h2>METHODS</h2>
<p>These are the methods defined in the &quot;IO::Capture&quot; Module. This page will be discussing the module from the point of view of someone who wants to build a sub-class of &quot;IO::Capture&quot;.</p>
<p>Each method defined in the &quot;IO::Capture&quot; Module defines a public method, that then calls one or more private methods. <i>(Names starting with an</i> <i>underscore)</i> This allows you to override methods at a finer level of granularity, re-using as much of the functionality provided in the module as possible.</p>
<p>Of these internal methods, three are abstract methods that your will <b>have to</b> override if you want your module to <b>do</b> anything. The three are &quot;_start()&quot;, &quot;_retrieve_captured_text()&quot;. and &quot;_stop()&quot;.</p>
<p>Below are the public methods with the private methods that each uses immediately following.</p> <h3>new</h3>
<p>The &quot;new&quot; method creates a new &quot;IO::Capture&quot; object, and returns it to its caller. The object is implemented with a hash. Each key used by &quot;IO::Capture&quot; is named with the class name. I.e., 'IO::Capture::&lt;key_name&gt;'. This is to prevent name clashes with keys added by sub-class authors. Attributes can be set in the object by passing a hash reference as a single argument to <b>new()</b>.</p>

<pre>    my $capture = IO::Capture-&gt;new( { Key =&gt; 'value' } );
</pre>
<p>All elements from this hash will be added to the object, and will be available for use by children of IO::Capture.</p>

<pre>    my $key = $self-&gt;{'Key'};
</pre>
<p>The internal methods used are:</p>
<dl> 
<dt>&quot;_initialize()&quot;</dt> 
<dd>&quot;_initialize&quot; is called as soon as the empty object has been blessed. It adds the structure to the object that it will need. The &quot;IO::Capture&quot; module adds the following  <pre>    IO::Capture::messages      =&gt; []
    IO::Capture::line_pointer  =&gt;  1
    IO::Capture::status        =&gt;  'Ready',  # Busy when capturing
    </pre> </dd>
</dl> <h3>start</h3>
<p>The &quot;start&quot; method is responsible for saving the current state of the filehandle and or signal hander, and starting the data capture.</p>
<p>Start cannot be called if there is already a capture in progress. The &quot;stop&quot; must be called first.</p>
<p>These internal methods are called in this order.</p>
<dl> 
<dt>&quot;_check_pre_conditions&quot;</dt> 
<dd>&quot;_check_pre_conditions&quot; is used to make sure all the preconditions are met before starting a capture. The only precondition checked in &quot;IO::Capture&quot;, is to insure the &quot;Ready&quot; flag is &quot;on&quot;. I.e., There is not already a capture in progress. <p>If your module needs to make some checks, and you override this method, make sure you call the parent class &quot;_check_pre_conditions&quot; and check the results.</p>  <pre>    sub _check_pre_conditions {
        my $self = shift;
        return unless $self-&gt;SUPER::_check_pre_conditions;
    </pre> <p>An example of something you might want to check would be, to make sure STDERR is not already <i>tied</i> if you are going to be using &quot;tie&quot; on it.</p> <p><b>Must</b> return a boolean true for success, or false for failure. If a failure is indicated, an &quot;undef&quot; will be returned to the calling function, and an remaining private methods for &quot;start&quot; will <b>not</b> be run.</p> </dd> 
<dt>&quot;_save_current_configuration()&quot;</dt> 
<dd>&quot;_save_current_configuration&quot; in &quot;IO::Capture&quot; will save the state of &quot;STDERR&quot;, &quot;STDOUT&quot;, and $SIG{__WARN__}. They are saved in the hash keys 'IO::Capture::stderr_save', 'IO::Capture::stdout_save', and 'IO::Capture::handler_save'.  <pre>    # Save WARN handler
    $self-&gt;{'IO::Capture::handler_save'} = $SIG{__WARN__};
    # Dup stdout
    open STDOUT_SAVE, &quot;&gt;&amp;STDOUT&quot;;
    # Save ref to dup
    $self-&gt;{'IO::Capture::stdout_save'} = *STDOUT_SAVE;
    # Dup stderr
    open STDERR_SAVE, &quot;&gt;&amp;STDOUT&quot;;
    # Save ref to dup
    $self-&gt;{'IO::Capture::stderr_save'} = *STDERR_SAVE;
    </pre> <p>These saved values can be used in the &quot;_stop&quot; method to restore the original value to any you changed.</p>  <pre>    $SIG{__WARN__} = $self-&gt;{'IO::Capture::handler_save'};
    STDOUT = $self-&gt;{'IO::Capture::stdout_save'};
    STDERR = $self-&gt;{'IO::Capture::stderr_save'};
    </pre> <p><b>Must</b> return a boolean true for success, or false for failure. If a failure is indicated, an &quot;undef&quot; will be returned to the calling function.</p> </dd> 
<dt>&quot;_start&quot;</dt> 
<dd><b>Start the capture!</b> This is only an abstract method in &quot;IO::Capture&quot;. It will print a warning if called. Which should not happen, as the author of the sub-class will always be sure to override it with her/his own. :-) <p>This is the first of the three you need to define. You will likely use tie here. The included module &quot;IO::Capture:STDx&quot; (see IO::Capture::STDx or other module of your own or from CPAN. You will read it from the tied module and put it into the object in &quot;_retrieve_captured_text&quot;. See _retrieve_captured_text</p> <p><b>Must</b> return a boolean true for success, or false for failure. If a failure is indicated, an &quot;undef&quot; will be returned to the calling function.</p> </dd>
</dl> <h3>stop</h3>
<p>Stop capturing and return any filehandles and interrupt handlers that were changed, to their pre-start state. This <b>must</b> be called <b>before</b> calling &quot;read()&quot;. If you are looking for a way to interact with the process on the other side of the filehandle, take a look at the &quot;Other Modules on CPAN&quot;.</p>
<p><b>Must</b> return a boolean true for success, or false for failure. If a failure is indicated, an &quot;undef&quot; will be returned to the calling function.</p>
<dl> 
<dt>&quot;_retrieve_captured_text()&quot;</dt> 
<dd>Copy any text captured into the object here. For example, The modules in this package tie the filehandle to the (included) &quot;IO::Capture::STDx&quot; to collect the text. The data needs to be read out of the tied object before the filehandle is untied, so that is done here. In short, if you need to do any work before &quot;_stop&quot; is called, do it here. The &quot;_retrieve_capture_text&quot; in this base class just returns true without doing anything. <p><b>Must</b> return a boolean true for success, or false for failure. If a failure is indicated, an &quot;undef&quot; will be returned to the calling function. The &quot;_stop&quot; internal method will be called first.</p> </dd> 
<dt>&quot;_stop&quot;</dt> 
<dd>Do what needs to be done to put things back. Such as untie filehandles and put interrupt handlers back to what they were. The default &quot;_stop&quot; method defined in &lt;IO::Capture&gt; won't do anything, so you should. <p><b>Must</b> return a boolean true for success, or false for failure. If a failure is indicated, an &quot;undef&quot; will be returned to the calling function.</p> </dd>
</dl> <h3>read</h3>
<p>The &quot;read&quot; method is responsible for returning the data captured in the object. These internal methods will be run, in this order.</p>
<dl> 
<dt>&quot;_read()&quot;</dt> 
<dd>The internal method used to return the captured text. If called in <i>list</i> <i>context</i>, an array will be returned. (Could be a lot if you captured a lot) or called in <i>scalar context</i>, the line pointed to by the <i>line_pointer</i> will be returned and the <i>line_pointer</i> incremented.</dd>
</dl> <h2>Other Modules on CPAN</h2>
<p>If this module is not exactly what you were looking for, take a look at these. Maybe one of them will fit the bill.</p>
<ul> <li>IO::Filter - Generic input/output filters for Perl IO handles</li> <li>Expect - Expect for Perl</li> <li>Tie::Syslog - Tie a filehandle to Syslog. If you Tie STDERR, then all STDERR errors are automatically caught, or you can debug by Carp'ing to STDERR, etc. (Good for CGI error logging.)</li> <li>FileHandle::Rollback - FileHandle with commit and rollback</li>
</ul> <h2>See Also</h2>
<p>IO::Capture::Overview</p>
<p>IO::Capture::Stdout</p>
<p>IO::Capture::Stderr</p> <h2>AUTHORS</h2>
<p>Mark Reynolds reynolds&lt;at&gt;sgi.com</p>
<p>Jon Morgan jmorgan&lt;at&gt;sgi.com</p> <h2>MAINTAINED</h2>
<p>Maintained by Mark Reynolds. reynolds&lt;at&gt;sgi.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Mark Reynolds and Jon Morgan Copyright (c) 2004-2005 Mark Reynolds All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
