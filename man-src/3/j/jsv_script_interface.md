---

title: "jsv_script_interface(3)"
name: "jsv_script_interface"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jsv_script_interface/"
description: "jsv_script_interface – Grid Engine Job Submission Verifier Scripting Interface"
---

<p>jsv_is_param, jsv_get_param, jsv_del_param, jsv_sub_is_param, jsv_sub_get_param, jsv_sub_add_param, jsv_sub_del_param, jsv_is_env, jsv_get_env, jsv_add_env, jsv_mod_env, jsv_del_env, jsv_accept, jsv_correct, jsv_reject, jsv_reject_wait, jsv_show_params, jsv_show_envs, jsv_log_info, jsv_log_warning, jsv_log_error, jsv_main, jsv_logging_enabled - Grid Engine Job Submission Verifier Scripting Interface</p> <h2>SYNOPSIS</h2>
<pre><code>jsv_clear_params();
jsv_is_param(param_name);
jsv_get_param(param_name);
jsv_set_param(param_name, param_value);
jsv_del_param(param_name);
jsv_sub_is_param(param_name, variable_name);
jsv_sub_get_param(param_name, variable_name);
jsv_sub_add_param(param_name, variable_name, variable_value);
jsv_sub_del_param(param_name, variable_name);
jsv_clear_envs();
jsv_is_env(variable_name);
jsv_get_env(variable_name);
jsv_add_env(variable_name, variable_value);
jsv_mod_env(variable_name, variable_value);
jsv_del_env(variable_name);
jsv_accept(message);
jsv_correct(message);
jsv_reject(message);
jsv_reject_wait(message);
jsv_show_params();
jsv_show_envs();
jsv_log_info(message);
jsv_log_warning(message);
jsv_log_error(message);
jsv_main();
jsv_send_env();
jsv_on_start();
jsv_on_verify();</code></pre><h2>DESCRIPTION</h2>
<p>The functions documented here implement the server side of the JSV protocol as described in <i><a href="/docs/linux/man/1-jsv/">jsv</a></i>(1) (where &quot;server&quot; applies to both client- and server-side JSVs). These functions are available in Bourne shell (preferably using <i><a href="/docs/linux/man/1-bash/">bash</a></i>(1) for greater efficiency), TCL, Perl, or Python scripts after sourcing/including the files jsv_inlcude.sh, jsv_include.tcl, JSV.pm, or JSV.py. The files and corresponding JSV script templates are located in the directory <i>$SGE_ROOT/util/resources/jsv</i>. There is also a Java implementation which has a different structure, with Javadoc documentation normally in <i>$SGE_ROOT/doc/javadocs/jjsv</i>, and example files <i>SimpleJsv.java</i> and <i>jjsv.sh</i> in <i>$SGE_ROOT/util/resources/jsv</i>.</p>
<p>Note that Bourne shell server JSVs are discouraged because any problems with unintended expansion of job parameters represent a security hazard (with the qmaster running as the sgeadmin user). Also they may be relatively slow, and constitute a bottleneck in high-throughput clusters. However, shell JSVs may be faster using <i><a href="/docs/linux/man/1-bash/">bash</a></i>(1), even compared with a generally faster shell, since fewer external commands are invoked.</p>
<p>In the descriptions of routines here, a calling sequence like</p>
<p><b>function</b>(<i>arg1</i>, <i>arg2</i>)</p><p>should be interpreted for Bourne shell and Tcl scripts as</p><p><b>function</b> <i>arg1</i> <i>arg2</i></p> <h3>jsv_clear_params()</h3>
<p>This function clears all received job parameters that were stored during the last job verification process.</p> <h3>jsv_clear_envs()</h3>
<p>This function clears all received job environment variables that were stored during the last job verification process.</p> <h3>jsv_show_params()</h3>
<p>A call of this function reports all known job parameters to the counterpart of this script (client or master daemon thread). These parameters will be reported as info messages and appear either in the stdout stream of the client or in the message file of the master process.</p> <h3>jsv_show_envs()</h3>
<p>This function reports all known job environment variables to the counterpart of this script (client or master daemon thread). They will be reported as info messages and appear in the stdout stream of the client or in the message file of the master process.</p> <h3>jsv_is_param(<i>param_name</i>)</h3>
<p>This function returns whether or not a specific job parameter is available for the job which is currently being verified. Either the string <b>true</b> or <b>false</b> will be returned. The availability/absence of a job parameter does not mean that the corresponding command line switch was used/not used.</p>
<p>The values allowed for <i>param_name</i> are listed below. Find additional information in <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) describing the availability and value format. Job parameters written in capital letters are pseudo parameters. A detailed description for them can be found in <i><a href="/docs/linux/man/1-jsv/">jsv</a></i>(1). Note that</p>
<p>The following parameters directly reflect arguments of the same name supplied to the submission command (<i>qsub</i> etc.) or corresponding values specified with <i>qmon</i>: <br/> <b>A</b>, <b>a</b>, <b>ar</b>, <b>b</b>, <b>ckpt</b>, <b>dl</b>, <b>e</b>, <b>h</b>, <b>hold_jid</b>, <b>hold_jid_ad</b>, <b>i</b>, <b>j</b>, <b>js</b>, <b>M</b>, <b>m</b>, <b>masterq</b>, <b>N</b>, <b>notify</b>, <b>o</b>, <b>P</b>, <b>p</b>, <b>R</b>, <b>r</b>, <b>S</b>, <b>shell</b>, <b>tc</b>, <b>w</b> <br/> Other parameters are related to the submission command arguments as follows:</p>
<dl> 
<dt><b>ac</b></dt> 
<dd>The the job context. The outcome of the evaluation of all <b>-ac</b>, <b>-dc</b>, and <b>-sc</b> options is passed as a parameter with the name <b>ac</b>, whose value is a comma-separated list of variable/value pairs;</dd> 
<dt><b>binding_strategy</b>, <b>binding_type</b>, <b>binding_amount</b>, <b>binding_step</b>, <b>binding_socket</b>, <b>binding_core</b>, <b>binding_exp_n</b>, <b>binding_exp_socket<i>id</i></b>, <b>binding_exp_core<i>id</i></b></dt> 
<dd>The values passed to the <b>-binding</b> parameter are passed as multiple parameters to JSV instances. <b>binding_strategy</b> represents the strategy to be used and is one of: <b>linear</b>, <b>striding</b> or <b>explicit</b>. <b>binding_type</b> is the instance that should do the binding, one of: <b>env</b>, <b>set</b> or <b>pe</b>. <b>binding_socket</b> and <b>binding_core</b> are socket/core values whereas <b>binding_step</b> is the step size (used only for striding binding). The length of the socket/core value list of the explicit binding is reported as <b>binding_exp_n</b>. The <i>id</i> part of <b>binding_exp_socket</b><i>id</i> and <b>binding_exp_core</b><i>id</i> will be replaced by the position of the socket/core pair within the explicit binding list (0 &lt;= <i>id</i> &lt; <b>binding_exp</b><i>_n</i>). The first socket/core pair of the explicit binding will be reported with the parameter names <b>binding_exp_socket0</b> and <b>binding_exp_core0</b>. Values that do not apply for the specified binding will not be reported to JSV. E.g. <b>binding_step</b> will only be reported for the striding binding and all <b>binding_exp_...</b> values will only be passed if explicit binding was specified.</dd> 
<dt><b>c_interval</b></dt> 
<dd>Checkpoint interval, specified as a numeric value with <b>-c</b>;</dd> 
<dt><b>c_occasion</b></dt> 
<dd>Checkpoint &quot;occasion_specifier&quot; <b>-c</b>. <b></b>(<b>n</b>, <b>s</b>, <b>m</b>, or <b>x</b>) specified with <b>-c</b>;</dd> 
<dt><b>cwd</b></dt> 
<dd>Working directory, possibly specified with <b>-cwd</b> or <b>-wd</b>;</dd> 
<dt><b>display</b></dt> 
<dd>Reflects the <b>-display</b> submit argument and also sets job environment variable DISPLAY to the same value;</dd> 
<dt><b>l_hard</b></dt> 
<dd><b>-l</b> or <b>-hard</b> followed by <b>-l</b>;</dd> 
<dt><b>l_soft</b></dt> 
<dd><b>-soft</b> followed by <b>-l</b>;</dd> 
<dt><b>pe_name</b>, <b>pe_min</b>, <b>pe_max</b></dt> 
<dd>The PE name and range limits specified with <b>-pe</b>;</dd> 
<dt><b>q_hard</b></dt> 
<dd><b>-q</b>, or <b>-hard</b> followed by <b>-q</b>;</dd> 
<dt><b>q_soft</b></dt> 
<dd><b>-soft</b> followed by <b>-q</b>.</dd>
</dl>
<p>See <i><a href="/docs/linux/man/1-jsv/">jsv</a></i>(1) for explanation of the following pseudo parameters: <b>CLIENT</b>, <b>CMDNAME</b>, <b>CMDARGS</b>, <b>CMDARG<i>i</i></b><i>,</i> <b>CONTEXT</b>, <b>GROUP</b>, <b>JOB_ID</b>, <b>USER</b>, <b>VERSION</b>.</p> <h3>jsv_get_param(<i>param_name</i>)</h3>
<p>This function returns the value of a specific job parameter <i>param_name</i>.</p>
<p>This value is only available if the function <b>jsv_is_param</b>() returns <b>true</b>. Otherwise an empty string is returned.</p>
<p>Find a list of allowed parameter names in the section for the function <b>jsv_is_param</b>().</p> <h3>jsv_set_param(<i>param_name</i>, <i>param_value</i>)</h3>
<p>This function changes the job parameter <i>param_name</i> to the value <i>param_value</i>.</p>
<p>If <i>param_value</i> is an empty string then the corresponding job parameter will be deleted, similarly to the function <b>jsv_del_param</b>(). As a result, the job parameter is not available, as if the corresponding command line switch was not specified during job submission.</p>
<p>For boolean parameters that only accept the values <b>yes</b> or <b>no</b> it is not allowed to pass an empty string as <i>param_value</i><i>.</i></p>
<p>Also for the parameters <b>c</b> and <b>m</b> it is not allowed to use empty strings. Details can be found in <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1).</p> <h3>jsv_del_param(<i>param_name</i>)</h3>
<p>This function deletes the job parameter <i>param_name</i>.</p>
<p>Find a list of allowed parameter names in the section for the function <b>jsv_is_param</b>().</p> <h3>jsv_sub_is_param(<i>param_name</i>, <i>variable_name</i>)</h3>
<p>Some job parameters are lists that can contain multiple variables with an optional value.</p>
<p>This function returns <b>true</b> if a job's parameters contain the list-valued <i>param_name</i>, with <i>variable_name</i> in the list; otherwise it returns <b>false</b>. <b>false</b> might also indicate that the parameter list itself is not available. Use the function <b>jsv_is_param</b>() to check if the parameter list is not available.</p>
<p>The following parameters are list parameters. The second column describes the corresponding variable names to be used. The third column contains a dash (-) if there is no value (<i>variable_value</i>) allowed with the function <b>jsv_sub_add_param</b>() or <b>jsv_sub_get_param</b>() will return always an empty string. A question mark (?) shows that the value is optional.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td><b>param_name</b> </td> <td> <b>description of variable_name</b> </td> <td> <b>variable_value</b></td> </tr> <tr> <td>ac </td> <td> job context variable name </td> <td> </td> </tr> <tr> <td>hold_jid </td> <td> job identifier </td> <td> -</td> </tr> <tr> <td>hold_jid_id </td> <td> array job identifier </td> <td> -</td> </tr> <tr> <td>l_hard </td> <td> complex attribute name </td> <td> ?</td> </tr> <tr> <td>l_soft </td> <td> complex attribute name </td> <td> ?</td> </tr> <tr> <td>M </td> <td> mail address </td> <td> -</td> </tr> <tr> <td>masterq </td> <td> cluster queue name or </td> <td> -</td> </tr> <tr> <td> </td> <td> queue instance name </td> <td> </td> </tr> <tr> <td>q_hard </td> <td> cluster queue name or </td> <td> -</td> </tr> <tr> <td> </td> <td> queue instance name	 </td> <td> </td> </tr> <tr> <td>q_soft </td> <td> cluster queue name or </td> <td> -</td> </tr> <tr> <td> </td> <td> queue instance name </td> <td> </td> </tr>
</table> <h3>jsv_sub_get_param(<i>param_name</i>, <i>variable_name</i>)</h3>
<p>Some job parameters are lists that can contain multiple variables with an optional value.</p>
<p>This function returns the value of a variable <i>variable_name</i> in the parameter list <i>param_name</i>. For sub list elements that have no value an empty string will be returned.</p>
<p>Find a list of allowed parameter names (<i>param_name</i>) and variable names (<i>variable_name</i>) in the section for the function <b>jsv_sub_is_param</b>().</p> <h3>jsv_sub_add_param(<i>param_name</i>, <i>variable_name</i>, <i>variable_value</i>)</h3>
<p>Some job parameters are lists that can contain multiple variables with an optional value.</p>
<p>This function either adds a new variable with a new value or it modifies the value if the variable is already in the list. <i>variable_value</i> is optional, and if it is not supplied the variable has no value.</p>
<p>Find a list of allowed parameter names (<i>param_name</i>) and variable names (<i>variable_name</i>) in the section for the function <b>jsv_sub_is_param</b>().</p> <h3>jsv_sub_del_param(<i>param_name</i>, <i>variable_name</i>)</h3>
<p>Some job parameters are lists which can contain multiple variables with an optional value.</p>
<p>This function deletes a variable <i>variable_name</i> and, if available, the corresponding value. If <i>variable_name</i> is not available in the job parameter then the command will be ignored.</p>
<p>Find a list of allowed parameter names (<i>param_name</i>) and variable names (<i>variable_name </i>) in the section for the function <b>jsv_sub_is_param</b>().</p> <h3>jsv_is_env(<i>variable_name</i>)</h3>
<p>If the function returns <b>true</b>, then the job environment variable with the name <i>variable_name</i> exists in the job currently being verified, and <b>jsv_get_env</b>() can be used to retrieve the value of that variable. If the function returns <b>false</b>, then the job environment variable does not exist.</p> <h3>jsv_get_env(<i>variable_name</i>)</h3>
<p>This function returns the value of a job environment variable <i>variable_name</i>.</p>
<p>This variable has to be passed with the <i>qsub</i> command line switch <b>-v</b> or <b>-V</b>, and passing of environment variable data to JSV scripts has to be enabled. Environment variable data are passed when the function <b>jsv_send_env</b>() is called in the callback function <b>jsv_on_start</b>().</p>
<p>If the variable does not exist, or if environment variable information is not available, then an empty string will be returned.</p> <h3>jsv_add_env(<i>variable_name</i>, <i>variable_value</i>)</h3>
<p>This function adds an additional environment variable to the set of variables that will exported to the job when it is started. As a result the <i>variable_name</i> and <i>variable_value</i> become available, as if <b>-v</b> Or <b>-V</b> was specified during job submission.</p>
<p><i>variable_value</i> is optional. If an empty string is passed, then the variable is defined without a value.</p>
<p>If <i>variable_name</i> already exists in the set of job environment variables, the corresponding value will be replaced by <i>variable_value</i>, as if the function <b>jsv_mod_env</b>() was used. If an empty string is passed then the old value will be deleted.</p>
<p>To delete an environment variable, the function <b>jsv_del_env</b>() has to be used.</p> <h3>jsv_mod_env(<i>variable_name</i>, <i>variable_value</i>)</h3>
<p>This function modifies an existing environment variable that is in the set of variables which will exported to the job when it is started. As a result, the <i>variable_name</i> and <i>variable_value</i> will be available as if <b>-v</b> Or <b>-V</b> was specified during job submission.</p>
<p><i>variable_value</i> is optional. If an empty string is passed, then the variable is defined without a value.</p>
<p>If <i>variable_name</i> does not already exist in the set of job environment variables, then the corresponding name and value will be added as if the function <b>jsv_add_env</b>() was used.</p>
<p>To delete a environment variable, use the function <b>jsv_del_env</b>().</p> <h3>jsv_del_env(<i>variable_name</i>)</h3>
<p>This function removes job environment variable <i>variable_name</i> from the set of variables that will be exported to the job when it is started.</p>
<p>If <i>variable_name</i> does not already exist in the set of job environment variables then the command is ignored.</p>
<p>To change the value of a variable use the function <b>jsv_mod_env</b>(); to add a new value, call the function <b>jsv_add_env</b>().</p> <h3>jsv_accept(<i>message</i>)</h3>
<p>This function can only be used in <b>jsv_on_verify</b>(). After it has been called, the function <b>jsv_on_verify</b>() has to return immediately.</p>
<p>A call to this function indicates that the job that is currently being verified should be accepted as it was initially provided. All job modifications that might have been applied in <b>jsv_on_verify</b>() before this function was called, are then ignored.</p>
<p>Instead of calling <b>jsv_accept</b>() in <b>jsv_on_verify</b>(), the functions <b>jsv_correct</b>(), <b>jsv_reject</b>() or <b>jsv_reject_wait</b>() can be called, but only one of these functions can be used at a time.</p> <h3>jsv_correct(<i>message</i>)</h3>
<p>This function can only be used in <b>jsv_on_verify</b>(). After it has been called, the function <b>jsv_on_verify</b>() has to return immediately.</p>
<p>A call to this function indicates that the job that is currently being verified has to be modified before it can be accepted. All job parameter modifications that were previously applied will be committed and the job will be accepted. &quot;Accept&quot; in that case means that the job will either be passed to the next JSV instance for modification or that it is passed to that component in the master daemon that adds it to the master data store when the last JSV instance has verified the job.</p>
<p>Instead of calling <b>jsv_correct</b>() in <b>jsv_on_verify</b>(), the functions <b>jsv_accept</b>(), <b>jsv_reject</b>() or <b>jsv_reject_wait</b>() can be called, but only one of these functions can be used.</p> <h3>jsv_reject(<i>message</i>)</h3>
<p>This function can only be used in <b>jsv_on_verify</b>(). After it has been called the function <b>jsv_on_verify</b>() has to return immediately.</p>
<p>The job that is currently being verified will be rejected. <i>message</i> will be passed to the client application that tried to submit the job. Commandline clients like <i>qsub</i> will print that message to stdout to inform the user that the submission has failed.</p>
<p><b>jsv_reject_wait</b>() should be called if the user may try to submit the job again. <b>jsv_reject_wait</b>() indicates that the verification process might be successful in the future.</p>
<p>Instead of calling <b>jsv_reject</b>() in <b>jsv_on_verify</b>(), the functions <b>jsv_accept()</b>, <b>jsv_correct</b>() or <b>jsv_reject_wait</b>() can be called, but only one of these functions can be used.</p> <h3>jsv_reject_wait(<i>message</i>)</h3>
<p>This function can only be used in <b>jsv_on_verify</b>(). After it has been called the function <b>jsv_on_verify</b>() has to return immediately.</p>
<p>The job which is currently verified will be rejected. <i>message</i> will be passed to the client application, that tries to submit the job. Commandline clients like <i>qsub</i> will print that message to stdout to inform the user that the submission has failed.</p>
<p>This function should be called if the user who tries to submit the job might have a chance to submit the job later. <b>jsv_reject</b> indicates that the verified job will also be rejected in future.</p>
<p>Instead of calling <b>jsv_reject_wait</b>() in <b>jsv_on_verify</b>() the functions <b>jsv_accept</b>(), <b>jsv_correct</b>() or <b>jsv_reject</b>() can be called, but only one of these functions can be used.</p> <h3>jsv_log_info(<i>message</i>)</h3>
<p>This function sends an info <i>message</i> to the client or master daemon instance that started the JSV script.</p>
<p>For client JSVs, this means that the command line client will get the information and print it to the stdout stream. Server JSVs will print that message as an info message to the master daemon message file.</p>
<p>If <i>message</i> is missing then an empty line will be printed.</p> <h3>jsv_log_warning(<i>message</i>)</h3>
<p>This function sends a warning <i>message</i> to the client or master daemon instance that started the JSV script.</p>
<p>For client JSVs, this means that the command line client will get the information and print it to the stdout stream. Server JSVs will print that message as a warning message to the master daemon message file.</p>
<p>If <i>message</i> is missing then an empty line will be printed.</p> <h3>jsv_log_error(<i>message</i>)</h3>
<p>This function sends an error <i>message</i> to the client or master daemon instance that started the JSV script.</p>
<p>For client JSVs, this means that the command line client will get the information and print it to the stdout stream. Server JSVs will print that message as an error message to the master daemon message file.</p>
<p>If <i>message</i> is missing then an empty line will be printed.</p> <h3>jsv_send_env()</h3>
<p>This function can only be used in <b>jsv_on_start</b>(). If it is used there, then the job environment information will be available in <b>jsv_on_verify</b>() for the next job that is scheduled to be verified.</p>
<p>This function must be called for the functions <b>jsv_show_envs()</b>, <b>jsv_is_env</b>(), <b>jsv_get_env</b>(), <b>jsv_add_env</b>() and <b>jsv_mod_env</b>() to behave correctly.</p>
<p>Job environments might become very big (10kB and more). This will slow down the executing component (submit client or master daemon thread). For this reason, job environment information is not passed to JSV scripts by default.</p>
<p>Please note also that the data in the job environment can't be verified by Grid Engine and might therefore contain values which could be misinterpreted in the script environment and cause security issues.</p> <h3>jsv_main()</h3>
<p>This function has to be called in the main function in JSV scripts. It implements the JSV protocol and performs the communication with client and server components which might start JSV scripts.</p>
<p>This function does not return immediately. It returns only when the &quot;QUIT&quot; command is sent by the client or server component.</p>
<p>During the communication with client and server components, this function triggers two callback functions for each job that should be verified. First <b>jsv_on_start</b>() and later on <b>jsv_on_verify</b>().</p>
<p><b>jsv_on_start</b>() can be used to initialize certain things that might be needed for the verification process. <b>jsv_on_verify</b>() does the verification process itself.</p>
<p>The function <b>jsv_send_env</b>() can be called in <b>jsv_on_start</b>() so that the job environment is available in <b>jsv_on_verify</b>().</p>
<p>The following functions can only be used in <b>jsv_on_verify</b>(). Simple job parameters can be accessed/modified with: <b>jsv_is_param</b>, <b>jsv_get_param</b>, <b>jsv_set_param</b> and <b>jsv_del_param</b>.</p>
<p>List based job parameters can be accessed with: <b>jsv_sub_is_param</b>, <b>jsv_sub_get_param</b>, <b>jsv_sub_add_param</b> and <b>jsv_sub_del_param</b>.</p>
<p>If the environment was requested with <b>jsv_send_env</b>() in <b>jsv_on_start</b>() then the environment can be accessed/modified with the following commands: <b>jsv_is_env</b>, <b>jsv_get_env</b>, <b>jsv_add_env</b>, <b>jsv_mod_env</b> and <b>jsv_del_env</b>.</p>
<p>Jobs can be accepted/rejected with the following: <b>jsv_accept</b>, <b>jsv_correct</b>, <b>jsv_reject</b> and <b>jsv_reject_wait</b>.</p>
<p>The following functions send messages to the calling component of a JSV that will either appear on the stdout stream of the client or in the master message file. This is especially useful when new JSV scripts should be tested: <b>jsv_show_params</b><b>, </b><b>jsv_show_envs</b><b>, </b><b>jsv_log_info</b><b>,</b> <b></b><b>jsv_log_warning</b><b> and </b><b>jsv_log_error</b><b>.</b></p> <h3>jsv_on_start()</h3>
<p>This is a callback function that has to be defined by the creator of a JSV script. It is called for every job a short time before the verification process of a job starts.</p>
<p>Within this function <b>jsv_send_env</b> can be called to request job environment information for the next job scheduled to be verified.</p>
<p>After this function returns <b>jsv_on_verify</b>() will be called. This function does the verification process itself.</p> <h3>jsv_on_verify()</h3>
<p>This is a callback function that has to be defined by the creator of a JSV script. It is called for every job, and when it returns the job will either be accepted or rejected. Find implementation examples in the directory <i>$SGE_ROOT/util/resources/jsv</i>.</p>
<p>The logic of this function completely depends on its creator. The creator has only to take care that one of the functions <b>jsv_accept</b>(), <b>jsv_reject</b>(), <b>jsv_reject_wait</b>() or <b>jsv_correct</b>() is called before the function returns.</p> <h3>jsv_logging_enabled</h3>
<p>Setting this variable to <b>true</b> produces logging output tracing the JSV protocol, sent to a file of the form <b>/tmp/jsv_$$.log</b>. In the case of shell JSVs, it may be set in the environment of the job submission to effect logging without modifying the script.</p> <h2>EXAMPLES</h2>
<p>Find in the table below the returned values for the &quot;*is*&quot; and &quot;*get*&quot; functions when following job is submitted:</p> <pre>qsub -l mem=1G,mem2=200M -l a=lx-amd64 ...
</pre>
<table> <tr> <td>function call </td> <td> returned value </td> </tr> <tr> <td></td> <td></td> </tr> <tr> <td>jsv_is_param(l_hard) </td> <td> &quot;true&quot;</td> </tr> <tr> <td>jsv_get_param(l_hard) </td> <td> &quot;mem=1G,mem2=200M,a=lx-amd64&quot;</td> </tr> <tr> <td>jsv_sub_is_param(l_hard,mem) </td> <td> &quot;true&quot;</td> </tr> <tr> <td>jsv_sub_get_param(l_hard,mem) </td> <td> &quot;1G&quot;</td> </tr> <tr> <td>jsv_sub_is_param(l_hard,mem3) </td> <td> &quot;false&quot;</td> </tr> <tr> <td>jsv_sub_get_param(l_hard,mem3) </td> <td> &quot;&quot;</td> </tr> <tr> <td>jsv_sub_is_param(l_hard,a) </td> <td> &quot;true&quot;</td> </tr> <tr> <td>jsv_sub_get_param(l_hard,a) </td> <td> &quot;lx-amd64&quot;</td> </tr> <tr> <td>jsv_sub_is_param(l_hard,arch) </td> <td> &quot;false&quot;</td> </tr> <tr> <td>jsv_sub_get_param(l_hard,arch) </td> <td> &quot;&quot;</td> </tr>
</table> <h2>FILES</h2>
<pre>Include files:
<i>$SGE_ROOT/util/resources/jsv/jsv_include.sh</i>
<i>$SGE_ROOT/util/resources/jsv/jsv_include.tcl</i>
<i>$SGE_ROOT/util/resources/jsv/JSV.pm</i>
Example files:
<i>$SGE_ROOT/util/resources/jsv/jsv.sh</i>
<i>$SGE_ROOT/util/resources/jsv/jsv.tcl</i>
<i>$SGE_ROOT/util/resources/jsv/jsv.pl</i>
<i>$SGE_ROOT/util/resources/jsv/jjsv.sh</i>
<i>$SGE_ROOT/util/resources/jsv/SimpleJsv.java</i></pre>
<p>Debugging log file: <br/> <i>/tmp/jsv_$$.log</i></p> <h2>BUGS</h2>
<p>Complex names seen by the script are not canonicalized, i.e. if the name and shortcut vary, it is necessary to consider both.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-jsv/">jsv</a></i>(1), <i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1), <i>qlogin</i>(1), <i><a href="/docs/linux/man/1-qmake/">qmake</a></i>(1), <i>qrsh</i>(1), <i>qsh</i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/1-qtcsh/">qtcsh</a></i>(1),</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
