---
title: "Dpkg::IPC(3)"
name: "dpkg-ipc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-ipc/"
description: "Dpkg::IPC – helper functions for IPC"
---

<p>Dpkg::IPC – helper functions for IPC</p> <h2>DESCRIPTION</h2>
<p>Dpkg::IPC offers helper functions to allow you to execute other programs in an easy, yet flexible way, while hiding all the gory details of IPC (Inter-Process Communication) from you.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pid = spawn(%opts)</dt> 
<dd>Creates a child process and executes another program in it. The arguments are interpreted as a hash of options, specifying how to handle the in and output of the program to execute. Returns the pid of the child process (unless the wait_child option was given). <p>Any error will cause the function to exit with one of the Dpkg::ErrorHandling functions.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>exec</b> (required)</dt> 
<dd>Can be either a scalar, i.e. the name of the program to be executed, or an array reference, i.e. the name of the program plus additional arguments. Note that the program will never be executed via the shell, so you can't specify additional arguments in the scalar string and you can't use any shell facilities like globbing.</dd> 
<dt><b>from_file</b>, <b>to_file</b>, <b>error_to_file</b></dt> 
<dd>Filename as scalar. Standard input/output/error of the child process will be redirected to the file specified.</dd> 
<dt><b>from_handle</b>, <b>to_handle</b>, <b>error_to_handle</b></dt> 
<dd>Filehandle. Standard input/output/error of the child process will be dup'ed from the handle.</dd> 
<dt><b>from_pipe</b>, <b>to_pipe</b>, <b>error_to_pipe</b></dt> 
<dd>Scalar reference or object based on IO::Handle. A pipe will be opened for each of the two options and either the reading (&quot;to_pipe&quot; and &quot;error_to_pipe&quot;) or the writing end (&quot;from_pipe&quot;) will be returned in the referenced scalar. Standard input/output/error of the child process will be dup'ed to the other ends of the pipes.</dd> 
<dt><b>from_string</b>, <b>to_string</b>, <b>error_to_string</b></dt> 
<dd>Scalar reference. Standard input/output/error of the child process will be redirected to the string given as reference. Note that it wouldn't be strictly necessary to use a scalar reference for &quot;from_string&quot;, as the string is not modified in any way. This was chosen only for reasons of symmetry with &quot;to_string&quot; and &quot;error_to_string&quot;. &quot;to_string&quot; and &quot;error_to_string&quot; imply the &quot;wait_child&quot; option.</dd> 
<dt><b>wait_child</b></dt> 
<dd>Scalar. If containing a true value, <b>wait_child()</b> will be called before returning. The return value of <b>spawn()</b> will be a true value, not the pid.</dd> 
<dt><b>no_check</b></dt> 
<dd>Scalar. Option of the <b>wait_child()</b> call.</dd> 
<dt><b>nocheck</b></dt> 
<dd>Deprecated alias for no_check. It emits a deprecation warning, but if it is required for backwards compatibility it can be passed alongside <b>no_check</b> and the warning will not be emitted.</dd> 
<dt><b>timeout</b></dt> 
<dd>Scalar. Option of the <b>wait_child()</b> call.</dd> 
<dt><b>chdir</b></dt> 
<dd>Scalar. The child process will chdir in the indicated directory before calling exec.</dd> 
<dt><b>env</b></dt> 
<dd>Hash reference. The child process will populate %ENV with the items of the hash before calling exec. This allows exporting environment variables.</dd> 
<dt><b>delete_env</b></dt> 
<dd>Array reference. The child process will remove all environment variables listed in the array before calling exec.</dd> 
<dt><b>sig</b></dt> 
<dd>Hash reference. The child process will populate %SIG with the items of the hash before calling exec. This allows setting signal dispositions.</dd> 
<dt><b>delete_sig</b></dt> 
<dd>Array reference. The child process will reset all signals listed in the array to their default dispositions before calling exec.</dd>
</dl> 
<dl> 
<dt>wait_child($pid, %opts)</dt> 
<dd>Takes as first argument the pid of the process to wait for. Remaining arguments are taken as a hash of options. Returns nothing. Fails if the child has been ended by a signal or if it exited non-zero. <p>Options:</p> </dd>
</dl> <dl> 
<dt>cmdline</dt> 
<dd>String to identify the child process in error messages. Defaults to &quot;child process&quot;.</dd> 
<dt>no_check</dt> 
<dd>If true do not check the return status of the child (and thus do not fail it has been killed or if it exited with a non-zero return code).</dd> 
<dt>nocheck</dt> 
<dd>Deprecated alias for no_check. It emits a deprecation warning, but if it is required for backwards compatibility it can be passed alongside <b>no_check</b> and the warning will not be emitted.</dd> 
<dt>timeout</dt> 
<dd>Set a maximum time to wait for the process, after that kill the process and fail with an error message.</dd>
</dl>  <h2>CHANGES</h2> <h3>Version 1.03 (dpkg 1.23.0)</h3>
<p>New options: <b>spawn()</b> and <b>wait_child()</b> now accept 'no_check'.</p>
<p>Deprecated options: 'nocheck' in <b>spawn()</b> and <b>wait_child()</b>.</p> <h3>Version 1.02 (dpkg 1.18.0)</h3>
<p>Change options: <b>wait_child()</b> now kills the process when reaching the 'timeout'.</p> <h3>Version 1.01 (dpkg 1.17.11)</h3>
<p>New options: <b>spawn()</b> now accepts 'sig' and 'delete_sig'.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p> <h2>SEE ALSO</h2>
<p>Dpkg, Dpkg::ErrorHandling.</p>
