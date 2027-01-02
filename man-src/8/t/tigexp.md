---
title: "tigexp(8)"
name: "tigexp"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tigexp/"
description: "tigexp – UNIX Security Checker Explanation Generator"
---

<p>tigexp – UNIX Security Checker Explanation Generator</p> <h2>SYNOPSIS</h2>
<p>tigexp msgid [msgid[msgid...]]</p><p>tigexp [-f|-F] [security_report]</p><h2>DESCRIPTION</h2>
<p><b>Tigexp</b> is used to generate explanations of the output from the <b>Tiger</b> security checking package. In the first form, <b>tigexp</b> will generate an explanation of each of the message ids listed. In the second form, the security report specified will be scanned and explanations generated. The <b>-f</b> option will generate one explanation for each unique message id in the security report, whereas the <b>-F</b> option will output the security report with explanations inserted after each entry in the report.</p>
<p>There are five different message levels produced by <b>Tiger</b>. Each of the message levels is the last letter of the message id. The levels are:</p>
<dl> 
<dt><i>ALERT</i></dt> 
<dd>A message of this level indicates that <b>Tiger</b> has detected a possible intrusion attempt or troublesome misconfiguration which can expose the whole system to attacks.</dd> 
<dt><i>FAIL</i></dt> 
<dd>Messages of this level indicate a violation of a generic security policy or a possible intrusion. Appropriate action should be taken to fix this security issue.</dd> 
<dt><i>WARN</i></dt> 
<dd>Messages of this level indicate a security issue which should be checked further and might indicate a probable vulnerability or exposure. Most <b>Tiger</b> messages appear in this category.</dd> 
<dt><i>INFO</i></dt> 
<dd>These includes information messages which are not necessarily a security violation but might be useful for the administrator. Note that the <i>tigerrc</i> configuration file through the <i>Tiger_Show_INFO_Msgs</i> option determines whether or not <b>Tiger</b> shows these items. The default behaviour is to <i>not</i> show them.</dd> 
<dt><i>ERROR</i></dt> 
<dd>These messages are errors in the execution of <b>Tiger</b> (or any of its scripts), this is probably due to a misconfiguration in the program, because of a problem in the installation or because a file needed for the test is missing. The script who outputs this error should be investigated further.</dd> 
<dt><i>CONFIG</i></dt> 
<dd>Messages with this level inform of stages in the configuration process of <b>Tiger</b>. They are not errors (otherwise <i>ERROR</i> would be used) but notices for the user running the program explaining, for example, which configuration might be used.</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-f</b></dt> 
<dd>Scan the indicated security report and generate explanations of it. One explanation will be generated for each unique message id in the security report. If the name of a security report is not given, then the report is read from stdin.</dd> 
<dt><b>-F</b></dt> 
<dd>Output the indicated security report with explanations inserted after each entry in the report. If the name of a security report is not given, then the report is read from stdin.</dd>
</dl> <h2>FILES</h2>
<p>$TIGERHOMEDIR/doc/explain.idx</p> <h2>SEE ALSO</h2>
<p><b>tiger</b>(8)</p> <h2>BUGS</h2>
<p>If the explanation index is out of date, it doesn't recognize it and generates junk.</p>
