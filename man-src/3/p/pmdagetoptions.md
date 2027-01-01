---
title: "pmdaGetOptions(3)"
name: "pmdagetoptions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdagetoptions/"
description: "pmdaGetOpt, pmdaGetOptions – get options from arguments, parsing generic PMDA options"
---

<p><b>pmdaGetOpt</b>, <b>pmdaGetOptions</b> - get options from arguments, parsing generic PMDA options</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaGetOptions(int <i>argc</i>, <br/> char *const *<i>argv</i>, pmdaOptions *<i>opts</i>, pmdaInterface *<i>dispatch</i>); <br/> <br/> int pmdaGetOpt(int <i>argc</i>, <br/> char *const *<i>argv</i>, const char *<i>optstring</i>, pmdaInterface *<i>dispatch</i>, int *<i>err</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>These functions are wrappers for <b>pmgetopt_r</b>(3). The behavior of each function is that certain options are assumed to have a predefined behavior which initializes several fields in the <b>pmdaInterface</b> structure. The <b>pmdaGetOptions</b> interface allows both short and long options to be given, whereas <b>pmdaGetOpt</b> allows for short form options only.</p>
<p>The options that both <b>pmdaGetOptions</b> and <b>pmdaGetOpt</b> will trap are:</p>
<dl> 
<dt><b>-D</b><i>debugspec</i></dt> 
<dd>Set the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) debugging options to <i>debugspec</i>, as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). Used for controlling levels of trace output while debugging.</dd> 
<dt><b>-d</b><i>domain</i></dt> 
<dd>Set the <i>domain</i> number of this agent.</dd> 
<dt><b>-h</b><i>helpfile</i></dt> 
<dd>Obtain the help text (see <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3)) for the metrics from this file rather than from the path specified with <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</dd> 
<dt><b>-i</b><i>port</i></dt> 
<dd>Expect PMCD to connect on inet <i>port</i> (number or name).</dd> 
<dt><b>-6</b><i>port</i></dt> 
<dd>Expect PMCD to connect on ipv6 <i>port</i> (number or name).</dd> 
<dt><b>-l</b><i>logfile</i></dt> 
<dd>Redirect diagnostics and trace output to <i>logfile</i>.</dd> 
<dt><b>-p</b></dt> 
<dd>Expect PMCD to supply stdin/stdout pipe.</dd> 
<dt><b>-u</b><i>socket</i></dt> 
<dd>Expect PMCD to connect on unix domain <i>socket</i>.</dd>
</dl>
<p>The <b>pmdaGetOptions</b> interface will also capture the following options, and store them within the <i>opts</i> parameter:</p>
<dl> 
<dt><b>-U</b><i>username</i></dt> 
<dd>Set the user account name under which the PMDA should execute.</dd>
</dl>
<p>Only one of <b>-i</b>, <b>-6</b>, <b>-p</b> and <b>-u</b> may be specified. If none of these three options is given, a pipe (<b>-p</b>) is assumed. When these options are encountered by <b>pmdaGetOpt</b>, the option is processed and the next option is examined. Therefore, <b>pmdaGetOpt</b> will only return when an option other than those listed above is found, or the end of the list is reached. The returned value will be the argument or EOF, respectively.</p>
<p>A PMDA can control which of these options the program will accept with either the <i>opts</i> or <i>optstring</i> argument. To accept all the options, the PMDA should call <b>pmdaGetOptions</b> with the short_options field of the <i>opts</i> structure set to the PMDA_OPTIONS macro, or <b>pmdaGetOpt</b> with the option string &quot;D:d:h:i:l:pu:&quot;. Any PMDA specific options should be added to these strings in the style of <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3), and will be returned by both <b>pmdaGetOptions</b> and <b>pmdaGetOpt</b> if encountered.</p>
<p>When a command line option usage error is detected in the <b>pmdaGetOptions</b> interface, the error field of the <i>opts</i> structure will contain a non-zero error count.</p>
<p><b>pmdaGetOpt</b> takes a pointer to an int, <i>err</i>, which is used as an error count. This variable should be initialized to zero before <b>pmdaGetOpt</b> is first called, and tested when <b>pmdaGetOpt</b> returns EOF.</p>
<p>Neither <b>pmdaGetOptions</b> nor <b>pmdaGetOpt</b> modify their <i>argc</i> or <i>argv</i> parameters.</p>
<p>The global variables used by the system <b>getopt (3)</b> interface may also be used by the caller of <b>pmdaGetOpt</b> within the argument parsing loop.</p>
<p>On the other hand, the <b>pmdaGetOptions</b> interface does not utilize global variables at all (neither reading nor modifying them). Instead, these variables can be access via the <i>opts</i> fields of the same name.</p> <h2>CAVEAT</h2>
<p>The options <b>-D</b>, <b>-d</b>, <b>-i</b>, <b>-l</b>, <b>-p</b> and <b>-u</b> cannot be reused for other purposes by the PMDA, unless using the <i>override</i> method provided by the <b>pmdaGetOptions</b> interface, which operates in the same way as described for the <b>pmGetOptions</b>(3) interface used by PMAPI client tools.</p>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p>Both <b>pmdaGetOptions</b> and <b>pmdaGetOpt</b> will display the same error messages as <b>getopt</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1), <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3), <b>pmgetopt_r</b>(3), <b>pmGetOptions</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) and <b><a href="/docs/linux/man/3-pmdatext/">pmdaText</a></b>(3).</p>
