---
title: "Carp::Datum::Cfg(3)"
name: "carp-datum-cfg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-datum-cfg/"
description: "Carp::Datum::Cfg – Dynamic Debug Configuration Setting for Datum"
---

<p>Carp::Datum::Cfg – Dynamic Debug Configuration Setting for Datum</p> <h2>SYNOPSIS</h2>
<pre><code> # In application's main
 use Carp::Datum qw(:all on);      # turns Datum "on" or "off"
 DLOAD_CONFIG(-file =&gt; "./debug.cf", -config =&gt; "config string");</code></pre><h2>DESCRIPTION</h2>
<p>By using the DLOAD_CONFIG function in an application's main file, a debugging configuration can be dynamically loaded to define a particular level of debug/trace flags for a specific sub-part of code.</p>
<p>For instance, the tracing can be turned off when entering a routine of a designated package. That is very useful for concentrating the debugging onto the area that is presently developed and/or to filter some verbose parts of code (recursive function call), when they don't need to be monitored to fix the problem.</p> <h2>EXAMPLE</h2>
<p>Before the obscure explaination of the grammar, here is an example of what can be specified by dynamic configuration:</p>

<pre>  /* 
   * flags definition: macro that can be used in further configuration
   * settings
   */
  flags common {
      all(yes);
      trace(yes): all;
  }
  flags silent {
      all(yes);
      flow(no);
      trace(no);
      return(no);
  }
  /*
   * default setting to use when there is no specific setting 
   * for the area
   */
  default common;
  /*
   * specific settings for specific areas
   */
  routine &quot;context&quot;, &quot;cleanup&quot;                 { use silent; }
  routine &quot;validate&quot;, &quot;is_num&quot;, &quot;is_greater&quot;   { use silent; }
  file &quot;Keyed_Tree.pm&quot;                         { use silent; }
  file &quot;Color.pm&quot; {
      use silent; 
      trace(yes): emergency, alert, critical;
  }
  cluster &quot;CGI::MxScreen&quot; {
      use silent; 
      assert(no);
      ensure(no);
  }
  /*
   * aliasing to reduce the trace output line length
   */
  alias &quot;/home/dehaudtc/usr/perl/lib/site_perl/5.6.0/CGI&quot; =&gt; &quot;&lt;PM&gt;&quot;;
</pre> <h2>INTERFACE</h2>
<p>The only user interface is the &quot;DLOAD_CONFIG&quot; routine, which expects the following optional named parameters:</p>
<dl> 
<dt>&quot;-config&quot; =&gt; <i>string</i></dt> 
<dd>Give an inlined configuration string that is appended to the one defined by &quot;-file&quot;, if any.</dd> 
<dt>&quot;-file&quot; =&gt; <i>filename</i></dt> 
<dd>Specifies the configuration file to load to initialize the debugging and tracing flags to be used for this run.</dd>
</dl> <h2>CONFIGURATION DIRECTIVES</h2> <h3>Main Configuration Directives</h3>
<p>The following main directives can appear at a nesting level of 0. The syntax unit known as <i>BLOCK</i> is a list of semi-colon terminated directives held within curly braces.</p>
<dl> 
<dt>&quot;alias&quot; <i>large_path</i> =&gt; <i>short_path</i></dt> 
<dd>Defines an alias to be used during tracing. The <i>large_path</i> string is replaced by the <i>short_path</i> in the logs. <p>For instance, given:</p>  <pre>  alias &quot;/home/dehaudtc/lib/CGI&quot; =&gt; &quot;&lt;CGI&gt;&quot;;
    </pre> <p>then a trace for file &quot;/home/dehaudtc/lib/CGI/Carp.pm&quot; would be traced as coming from file &quot;&lt;CGI&gt;/Carp.pm&quot;, which is nicer to read.</p> </dd> 
<dt>&quot;cluster&quot; <i>name1</i>, <i>name2</i> <i>BLOCK</i></dt> 
<dd>The <i>BLOCK</i> defines the flags to be applied to all named clusters. A cluster is a set of classes under a given name scope. Cluster names are given by strings within double quotes, as in:  <pre>    cluster &quot;CGI::MxScreen&quot;, &quot;Net::MsgLink&quot; { use silent; }
    </pre> <p>This would apply to all classes under the &quot;CGI::MxScreen&quot; or &quot;Net::MsgLink&quot; name scopes, i.e. &quot;CGI::MxScreen::Screen&quot; would be affected.</p> <p>An exact match is attempted first, i.e. saying:</p>  <pre>    cluster &quot;CGI::MxScreen&quot;         { use verbose; }
    cluster &quot;CGI::MxScreen::Screen&quot; { use silent; }
    </pre> <p>would apply the <i>silent</i> flags for &quot;CGI::MxScreen::Screen&quot; but the <i>verbose</i> ones to &quot;CGI::MxScreen::Tie::Stdout&quot;.</p> </dd> 
<dt>&quot;default&quot; <i>name</i>|<i>BLOCK</i>.</dt> 
<dd>Specifies the default flags that should apply. The default flags can be given by providing the <i>name</i> of flags, defined by the &quot;flags&quot; directive, or by expansing them in the following <i>BLOCK</i>. <p>For instance:</p>  <pre>    default silent;
    </pre> <p>would say that the flags to apply by default are the ones defined by an earlier &quot;flags silent&quot; directive. Not expanding defaults allows for quick switching by replacing <i>silent</i> with <i>verbose</i>. It is up to the module user to define what is meant by that though.</p> </dd> 
<dt>&quot;file&quot; <i>name1</i>, <i>name2</i> <i>BLOCK</i></dt> 
<dd>The <i>BLOCK</i> defines the flags to be applied to all named files. File names are given by strings withing double quotes, as in:  <pre>    file &quot;foo.pm&quot;, &quot;bar.pm&quot; { use silent; }
    </pre> <p>This would apply to all files named &quot;foo.pm&quot; or &quot;bar.pm&quot;, whatever their directory, i.e. it would apply to &quot;/tmp/foo.pm&quot; as well as &quot;../bar.pm&quot;.</p> <p>An exact match is attempted first, i.e. saying:</p>  <pre>    file &quot;foo.pm&quot;      { use verbose; }
    file &quot;/tmp/foo.pm&quot; { use silent; }
    </pre> <p>would apply the <i>silent</i> flags for &quot;/tmp/foo.pm&quot; but the <i>verbose</i> ones to &quot;./foo.pm&quot;.</p> </dd> 
<dt>&quot;flags&quot; <i>name</i> <i>BLOCK</i></dt> 
<dd>Define a symbol <i>name</i> whose flags are described by the following <i>BLOCK</i>. This <i>name</i> can then be used in &quot;default&quot; and &quot;use&quot; directives. <p>For instance:</p>  <pre>    flags common {
        all(yes);
        trace(yes): all;
    }
    </pre> <p>would define the flags known as <i>common</i>, which can then be re-used, as in:</p>  <pre>    flags other {
        use common;         # reuses definiton of common flags
        panic(no);          # but switches off panic, enabled in common
    }
    </pre> <p>A flag symbol must be defined prior being used.</p> </dd> 
<dt>&quot;routine&quot; <i>name1</i>, <i>name2</i> <i>BLOCK</i></dt> 
<dd>The <i>BLOCK</i> defines the flags to be applied to all named routines. Routine names are given by strings within double quotes, as in:  <pre>    routine &quot;foo&quot;, &quot;bar&quot; { use silent; }
    </pre> <p>This would apply to all routines named &quot;foo&quot; or &quot;bar&quot;, whatever their package, for instance &quot;main::foo&quot; and &quot;x::bar&quot;.</p> </dd>
</dl> <h3>Debugging and Tracing Flags</h3>
<p>Debugging (and tracing) flags can be specified only within syntactic <i>BLOCK</i> items, as expected by main directives such as &quot;flags&quot; or &quot;file&quot;.</p>
<p>Following is a list of debugging flags that can be specified in the configuration. The order in which they are given in the file is significant: the <i>yes</i>/<i>no</i> settings are applied sequentially.</p>
<dl> 
<dt>&quot;use&quot; <i>name</i></dt> 
<dd>Uses flags defined by a &quot;flags&quot; directive under <i>name</i>. It acts as a recursive macro expansion (since &quot;use&quot; can also be specified in &quot;flags&quot;). The symbol <i>name</i> must have been defined earlier.</dd> 
<dt>flow(yes|no)</dt> 
<dd>Whether to print out the entering/exiting of routines. That implies the invocation of the &quot;DFEATURE&quot; function in the routines.</dd> 
<dt>return(yes|no)</dt> 
<dd>Whether to print out the returned when using the return &quot;DVAL&quot; and &quot;DARY&quot; routines.</dd> 
<dt>trace(yes|no)</dt> 
<dd>Whether to print out traces specified by the &quot;DTRACE&quot; function. By default all trace levels are affected. It may be followed by a list of trace levels affected by the directive, as in.  <pre>    trace(yes): emergency, alert, critical;
    </pre> <p>Trace levels are purely conventional, and have a strict one-to-one mapping with &quot;DTM_TRC_&quot; levels given at the &quot;DTRACE&quot; call. They are further described in &quot;Trace Levels&quot; below. There is one bit per defined trace level, contrary to the convention established by <b>syslog()</b>, for better tuning.</p> </dd> 
<dt>require(yes|no)</dt> 
<dd>Whether to evaluate the pre-condition given by &quot;DREQUIRE&quot;. But see &quot;Assertion Evaluation Note&quot; below.</dd> 
<dt>assert(yes|no)</dt> 
<dd>Whether to evaluate the assertion given by &quot;DASSERT&quot;. But see &quot;Assertion Evaluation Note&quot; below.</dd> 
<dt>ensure(yes|no)</dt> 
<dd>Whether to evaluate the post-condition given by &quot;DENSURE&quot;. But see &quot;Assertion Evaluation Note&quot; below.</dd> 
<dt>panic(yes|no)</dt> 
<dd>Whether to panic upon an assertion failure (pre/post condition or assertion). If not enabled, a simple warning is issued, tracing the assertion failure.</dd> 
<dt>stack(yes|no)</dt> 
<dd>Whether to print out a stack trace upon assertion failure.</dd> 
<dt>all(yes|no)</dt> 
<dd>Enable or disables <b>all</b> the previously described items.</dd>
</dl> <h3>Assertion Evaluation Note</h3>
<p>When &quot;Carp::Datum&quot; is switched off, the assertions are always monitored, and any failure is fatal. This is because a failing assertion is a Bad Thing in production mode. Also, since &quot;DREQUIRE&quot; and friends are not C macros but routines, the assertion expression is evaluated anyway, so it might as well be tested.</p>
<p>Therefore, a directive like:</p>

<pre>    require(no);
</pre>
<p>will only turn off monitoring of pre-conditions in debugging mode (e.g. because the interface is not finalized, or the clients do not behave properly yet).</p> <h3>Trace Levels</h3>
<p>Here is the list of trace flags that can be specified by the configuration:</p>

<pre>    Configuration    DTRACE flag
    -------------    -------------
              all    TRC_ALL
        emergency    TRC_EMERGENCY
            alert    TRC_ALERT
         critical    TRC_CRITICAL
            error    TRC_ERROR
          warning    TRC_WARNING
           notice    TRC_NOTICE
             info    TRC_INFO
            debug    TRC_DEBUG
</pre>
<p>A user could say something like:</p>

<pre>    trace(no): all;
    trace(yes): emergency, alert, critical, error;
</pre>
<p>Since flags are applied in sequence, the first directive turns all tracing flags to off, the second enables only the listed ones.</p> <h2>BUGS</h2>
<p>Some things are not fully documented.</p> <h2>AUTHORS</h2>
<p>Christophe Dehaudt and Raphael Manfredi are the original authors.</p>
<p>Send bug reports, hints, tips, suggestions to Dave Hoover at &lt;squirrel@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>Log::Agent</b>(3).</p>
