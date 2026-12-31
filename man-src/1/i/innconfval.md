---

title: "innconfval(1)"
name: "innconfval"
section: "1"
letter: "i"
url: "/docs/linux/man/1-innconfval/"
description: "innconfval – Get configuration parameters from configuration files"
---

<p>innconfval – Get configuration parameters from configuration files</p> <h2>SYNOPSIS</h2>
<p>innconfval [-pstv] [-f file] [-F filetype] [-i innconffile] [parameter ...]</p><p>innconfval -C [-i innconffile]</p><h2>DESCRIPTION</h2>
<p><b>innconfval</b> normally prints the values of the parameters specified on the command line, from <i>inn.conf</i>. By default, it just prints the parameter values, but if <b>-p</b>, <b>-s</b>, or <b>-t</b> are given, it instead prints the parameter and value in the form of a variable assignment in Perl, Bourne shell, or Tcl respectively. If no parameters are specifically requested, <b>innconfval</b> prints out all parameter values (this isn't particularly useful unless one of <b>-p</b>, <b>-s</b>, or <b>-t</b> were specified).</p>
<p>All parameters are taken from <i>inn.conf</i> except for <i>version</i>, which is always the version string of INN.</p>
<p>Use the <b>-f</b> and <b>-F</b> options to specify another configuration file from which to print the values of the parameters.</p>
<p>If given the <b>-C</b> option, <b>innconfval</b> instead checks <i>inn.conf</i>, reporting any problems found to standard error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Check <i>inn.conf</i> rather than printing out the values of parameters, and exit with status &quot;0&quot; if no problems are found and with status &quot;1&quot; otherwise.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the source configuration file for the type mentioned in the <b>-F</b> option. If not set, the default configuration file is used (that is to say the file in <i>pathetc</i> named like the type provided with <b>-F</b>). <i>file</i> must be a valid configuration file of that type and will be parsed the same as that type would be.</dd> 
<dt><b>-F</b> <i>filetype</i></dt> 
<dd><i>filetype</i> must either be &quot;inn.conf&quot; (the default) or &quot;inn-secrets.conf&quot;. It defines the type of configuration file to parse. <p>For instance, run &quot;innconfval -F inn-secrets.conf canlockuser&quot; to retrieve the <i>canlockuser</i> value from <i>inn-secrets.conf</i>.</p> <p>The default path to the configuration file of the requested type will be used, unless <b>-f</b> is given (or a specific source configuration file for <i>inn.conf</i> is set with <b>-i</b> and defines another <i>pathetc</i> location).</p> </dd> 
<dt><b>-i</b> <i>innconffile</i></dt> 
<dd>Use <i>innconffile</i> as the source configuration file for <i>inn.conf</i> rather than <i>inn.conf</i> in <i>pathetc</i>. <i>innconffile</i> must be a valid <i>inn.conf</i> file and will be parsed the same as <i>inn.conf</i> would be.</dd> 
<dt><b>-p</b></dt> 
<dd>Print out parameters as Perl assignment statements. The variable name will be the same as the configuration parameter, and string values will be enclosed in single quotes with appropriate escaping. Boolean values will be mapped to the strings &quot;true&quot; or &quot;false&quot;. List values will be mapped to an array of strings. NULL values are printed out with the &quot;undef&quot; value. <p>Here is an example:</p>  <pre>    $enableoverview = 'true';
    @extraoverviewadvertised = ( 'Newsgroups', 'Injection-Info' );
    @extraoverviewhidden = undef;
    $organization = 'Let\'s try nasty &quot;quotes&quot;';
    $maxforks = 10;
    </pre> <p>If <b>innconfval</b> is called via the Perl &quot;INN::Config&quot; module, all these variables are properly exported.</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Print out parameters as Bourne shell assignment statements. The variable name will be the configuration parameter name in all capitals, and all variables will be exported, if not NULL. String values will be enclosed in single quotes with appropriate escaping, and boolean values will be mapped to &quot;true&quot; or &quot;false&quot;. List values will be mapped to a space-separated string representing an array of strings (as Bourne shell does not recognize arrays, contrary to several other shells, an array cannot be returned for interoperability reasons). <p>Here is an example:</p>  <pre>    ENABLEOVERVIEW=true; export ENABLEOVERVIEW;
    EXTRAOVERVIEWADVERTISED='&quot;Newsgroups&quot; &quot;Injection-Info&quot;';
        export EXTRAOVERVIEWADVERTISED;
    ORGANIZATION='Let'\''s try nasty &quot;quotes&quot;'; export ORGANIZATION;
    MAXFORKS=10; export MAXFORKS;
    </pre> </dd> 
<dt><b>-t</b></dt> 
<dd>Print out parameters as Tcl assignment statements. The variable name will be the same as the configuration parameter name but with &quot;inn_&quot; prepended, and string variables will be escaped appropriately. Boolean values will be mapped to the strings &quot;true&quot; or &quot;false&quot;. List values will be mapped to an array of strings. NULL values are not printed out. <p>Here is an example:</p>  <pre>    set inn_enableoverview &quot;true&quot;
    set inn_extraoverviewadvertised { &quot;Newsgroups&quot; &quot;Injection-Info&quot; }
    set inn_organization &quot;Let's try nasty \&quot;quotes\&quot;&quot;
    set inn_maxforks 10
    </pre> </dd> 
<dt><b>-v</b></dt> 
<dd>Print INN's version and exit. This is equivalent to &quot;innconfval version&quot;.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), inn-secrets.conf(5), INN::<a href="/docs/linux/man/3-config/">Config</a>(3pm).</p>
