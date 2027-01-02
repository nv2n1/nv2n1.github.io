---
title: "Net::SIP::Debug(3)"
name: "net-sip-debug"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-debug/"
description: "Net::SIP::Debug – debugging of Net::SIP"
---

<p>Net::SIP::Debug – debugging of Net::SIP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SIP::Debug '1';
  use Net::SIP::Debug qw( Net::SIP*=0 Registrar=1 );
  Net::SIP::Debug-&gt;level(1);
  perl -MNet::SIP::Debug=1 app.pl</code></pre><h2>DESCRIPTION</h2>
<p>Provides debugging support for Net::SIP. Debugging can be enabled/disabled globally or per package and optional per subpackage.</p>
<p>It provides support for different debugging levels, e.g. the higher the level, the more debugging is done. The following levels are used:</p>
<ul> <li>1 - Debug messages for users.</li> <li>2 - Includes short SIP packet dumps of incoming and outgoing data.</li> <li>5 - Includes detailed SIP packet dumps for incoming and outgoing data.</li> <li>10 - Includes information about call flow, e.g. why packets get dropped etc.</li> <li>50 - Detailed debugging for programmers using Net::SIP.</li> <li>100 - Detailed debugging for core developers of Net::SIP.</li>
</ul> <h2>CLASS METHODS</h2>
<dl> 
<dt>import ( @ARGS )</dt> 
<dd>Extracts everything from arguments given to &quot;use&quot; which might be usable by <b>level</b> and forwards rest to Exporter. <p>If the argument is a reference to a subroutine it will be used for showing the debug message instead of printing it to STDERR. In this case the usual prefixes incl the time will not be added (useful for forwarding debug to syslog).</p> </dd> 
<dt>level ( @ARGS )</dt> 
<dd>Enables/disables debugging depending on @ARGS. @ARGS might contain the following specifications:</dd>
</dl> <dl> 
<dt>NUMBER</dt> 
<dd>NUMBER will be interpreted as the debugging level. It's used in <b>debug</b> etc to print only debug message which a level lower or equal to NUMBER.</dd> 
<dt>PACKAGE</dt> 
<dd>Enables debugging for package PACKAGE. PACKAGE might be a fully qualified package (e.g. &quot;Net::SIP::Registrar&quot;) or the &quot;Net&quot; or &quot;Net::SIP&quot; might be omitted (&quot;Registrar&quot;). If a &quot;*&quot; is added the debugging will also be enabled for subpackages, e.g. &quot;Endpoint*&quot; will enable debugging for Net::SIP::Endpoint and Net::SIP::Endpoint::Context too.</dd> 
<dt>PACKAGE=NUMBER</dt> 
<dd>Similar to the previous item, but this sets debugging level to NUMBER for the specified packages and thus can also be used to selectively disable debugging for some packages.</dd>
</dl> <p>If @ARGS is empty it will return the debugging level for the package which called this method (the first package in the caller stack which is not Net::SIP::Debug itself).</p> <dl> 
<dt>set_prefix ( PREFIX )</dt> 
<dd>Sets prefix used for debug messages to PREFIX. Default prefix is 'DEBUG:' but for instance for forking applications it might be useful to change this to &quot;DEBUG($$):&quot; or similar.</dd>
</dl> <h2>SUBROUTINES</h2>
<dl> 
<dt>DEBUG|debug ( [ LEVEL ],( MESSAGE | FMT,@ARG ))</dt> 
<dd>If debugging is enabled it will print debugging info to STDERR. If multiple arguments are given to the function they will be fed into <b>sprintf</b> to create a single message. <p>If the first argument looks like a number (see <b>looks_like_number</b> in Scalar::Util) it will be interpreted as the debug level for this message, e.g. if it is higher than the user specified debug level the message will not be printed.</p> <p>The MESSAGE (or the result from &quot;sprintf(FMT,@ARG)&quot;) will be prefixed by the caller package, the caller function and the line from which DEBUG was called. In front of the prefix the current time (as float time_t) and the string &quot;DEBUG:&quot; will be added.</p> <p>If the message consists of multiple lines each line will be prefixed by the prefix and all but the first line will also have a TAB added between prefix and message data.</p> <p>The function is by default exported as <b>DEBUG</b> and can by exported as <b>debug</b> too.</p> </dd> 
<dt>DEBUG_DUMP ( [ LEVEL ], @DATA )</dt> 
<dd>Will call <b>debug</b> with the output from Data::Dumpers <b>Dumper</b> if debugging is enabled. If @DATA has more than one item it will be fed as reference into <b>Dumper</b>, otherwise only the single item will be fed to <b>Dumper</b>. For the meaning of LEVEL see <b>debug</b>. <p>This function is exported by default.</p> </dd> 
<dt>stacktrace ( MESSAGE | FMT,@ARG )</dt> 
<dd>Uses the arguments in <b>debug</b>, but instead of writing a debug message to STDERR it will be used in Carp::longmess. Returns string with stacktrace.</dd> 
<dt>LEAK_TRACK ( REF )</dt> 
<dd>This is used internally for tracking leaks. It will rebless REF into a new class which behaves like the old one. Calls of LEAK_TRACK and DESTROY on this class will be tracked and shown. If Devel::Peek can be loaded it will <b>Dump</b> information about the REF on each call to LEAK_TRACK. <p>Exported by default.</p> </dd>
</dl> <h2>exported Variables</h2>
<dl> 
<dt>$DEBUG</dt> 
<dd>This variable is set to false if all kind of debugging is disabled. This variable is exported by default. It should not be changed. It is intended to be used as a quick check to save expensive calls of debugging functions if no debugging will be used anyway, i.e.:  <pre>    $DEBUG &amp;&amp; DEBUG(...)
    </pre> </dd>
</dl>
