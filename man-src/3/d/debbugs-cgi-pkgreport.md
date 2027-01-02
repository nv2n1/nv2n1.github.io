---
title: "Debbugs::CGI::Pkgreport(3)"
name: "debbugs-cgi-pkgreport"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-cgi-pkgreport/"
description: "Debbugs::CGI::Pkgreport – specific routines for the pkgreport cgi script"
---

<p>Debbugs::CGI::Pkgreport -- specific routines for the pkgreport cgi script</p>   <h2>BUGS</h2>
<p>None known.</p> <h3>generate_package_info</h3>
<pre>     generate_package_info($srcorbin,$package)
</pre>
<p>Generates the informational bits for a package and returns it</p> <h3>short_bug_status_html</h3>
<pre>     print short_bug_status_html(status =&gt; read_bug(bug =&gt; 5),
                                 options =&gt; \%param,
                                );
</pre>
<dl> 
<dt>status -- status hashref as returned by read_bug</dt> 
 
<dt>options -- hashref of options to pass to package_links (defaults to an empty hashref)</dt> 
 
<dt>bug_options -- hashref of options to pass to bug_links (default to an empty hashref)</dt> 
 
<dt>snippet -- optional snippet of information about the bug to display below</dt> 

</dl>
