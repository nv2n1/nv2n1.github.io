---
title: "oaradmissionrules(8)"
name: "oaradmissionrules"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oaradmissionrules/"
description: "oaradmissionrules – manage admission rules"
---

<p>oaradmissionrules – manage admission rules</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>oaradmissionrules</b> --show-all [options]</dt> 
<dd>Show all rules</dd> 
<dt><b>oaradmissionrules</b> --show &lt;rule-id&gt; [options]</dt> 
<dd>Show rule #rule-id</dd> 
<dt><b>oaradmissionrules</b> --new [options]</dt> 
<dd>Create a new rule</dd> 
<dt><b>oaradmissionrules</b> --modify &lt;rule-id&gt; [options]</dt> 
<dd>Modify rule #rule-id</dd> 
<dt><b>oaradmissionrules</b> --delete &lt;rule-id&gt;</dt> 
<dd>Delete rule #rule-id</dd>
</dl><h2>DESCRIPTION</h2>
<p>Show, create, modify or delete admission rules.</p>
<p>Admission rules are executed within oarsub. As a result, they provide to the administrator a mechanism to deeply interact with the job submission (e.g.: check or modify the resource request or job types set by the user).</p>
<p>Rules are run by order of priority, from the lower to the higher value.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --show-all</b></dt> 

</dl> <dl> 
<dt><b>-Y, --enabled</b></dt> 
<dd>Show enabled admission rules only</dd> 
<dt><b>-N, --disabled</b></dt> 
<dd>Show disabled admission rules only</dd>
</dl> 
<dl> 
<dt><b>-s, --show-all</b></dt> 
 
<dt><b>-s, --show</b> [rule-id]</dt> 

</dl> <dl> 
<dt><b>-I, --id</b></dt> 
<dd>Show #rule-id only</dd> 
<dt><b>-f, --full</b></dt> 
<dd>Show full script</dd> 
<dt><b>-H, --no-header</b></dt> 
<dd>Show script only</dd> 
<dt><b>-w, --to-file</b> [filename]</dt> 
<dd>Write script to file (%% replaced by #rule-id)</dd>
</dl> 
<dl> 
<dt><b>-n, --new</b></dt> 
 
<dt><b>-m, --modify</b> &lt;rule-id&gt;</dt> 

</dl> <dl> 
<dt><b>-e, --edit</b> [command]</dt> 
<dd>Edit script using the default editor, or command if provided</dd> 
<dt><b>-r, --from-file</b> &lt;filename&gt;</dt> 
<dd>Read script from file instead of running editor</dd> 
<dt><b>-P, --priotity</b> &lt;priority&gt;</dt> 
<dd>Set priority value for rule</dd> 
<dt><b>-Y, --enabled</b></dt> 
<dd>Enable admission rule</dd> 
<dt><b>-N, --disabled</b></dt> 
<dd>Disable admission rule</dd>
</dl> 
<dl> 
<dt><b>-d, --delete</b> &lt;rule-id&gt;</dt> 
<dd>No option</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print OAR version</dd>
</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
