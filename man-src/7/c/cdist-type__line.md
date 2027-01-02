---
title: "cdist-type__line(7)"
name: "cdist-type__line"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__line/"
description: "cdist-type__line – Manage lines in files"
---

<p>cdist-type__line – Manage lines in files</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to add lines and remove lines from files.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>after</b></dt> 
<dd>Insert the given line after this pattern.</dd> 
<dt><b>before</b></dt> 
<dd>Insert the given line before this pattern.</dd> 
<dt><b>file</b></dt> 
<dd>If supplied, use this as the destination file. Otherwise the object_id is used.</dd> 
<dt><b>line</b></dt> 
<dd>Specifies the line which should be absent or present. <p>Must be present, if state is 'present' or 'replace'. Ignored if regex is given and state is 'absent'.</p> </dd> 
<dt><b>regex</b></dt> 
<dd>If state is 'present', search for this pattern and if it matches add the given line. <p>If state is 'absent', ensure all lines matching the regular expression are absent.</p> <p>If state is 'replace', ensure all lines matching the regular expression are exactly 'line'.</p> <p>The regular expression is interpreted by awk's match function.</p> </dd> 
<dt><b>state</b></dt> 
<dd>'present', 'absent' or 'replace', defaults to 'present'.</dd> 
<dt><b>onchange</b></dt> 
<dd>The code to run if line is added, removed or updated.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>MESSAGES</h2> <dl> 
<dt><b>added</b></dt> 
<dd>The line was added.</dd> 
<dt><b>updated</b></dt> 
<dd>The line or its position was changed.</dd> 
<dt><b>removed</b></dt> 
<dd>The line was removed.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Manage a hosts entry for www.example.com.
__line /etc/hosts \
    --line '127.0.0.2 www.example.com'
# Manage another hosts entry for test.example.com.
__line hosts:test.example.com \
    --file /etc/hosts \
    --line '127.0.0.3 test.example.com'
# Remove the line starting with TIMEZONE from the /etc/rc.conf file.
__line legacy_timezone \
   --file /etc/rc.conf \
   --regex 'TIMEZONE=.*' \
   --state absent
# Insert a line before another one.
__line password-auth-local:classify \
    --file /etc/pam.d/password-auth-local \
    --line '-session required pam_exec.so debug log=/tmp/classify.log /usr/local/libexec/classify' \
    --before '^session[[:space:]]+include[[:space:]]+password-auth-ac$'
# Insert a line after another one.
__line password-auth-local:classify \
    --file /etc/pam.d/password-auth-local \
    --line '-session required pam_exec.so debug log=/tmp/classify.log /usr/local/libexec/classify' \
    --after '^session[[:space:]]+include[[:space:]]+password-auth-ac$'
# Uncomment as needed and set a value in a configuration file.
__line /etc/example.conf \
    --line 'SomeSetting SomeValue' \
    --regex '^(#[[:space:]]*)?SomeSetting[[:space:]]' \
    --state replace
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Steven Armstrong. Free use of this software is granted under the terms of the GNU General Public License version 3 (GPLv3).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
