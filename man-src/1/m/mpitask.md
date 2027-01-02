---
title: "mpitask(1)"
name: "mpitask"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpitask/"
description: "mpitask – Monitor MPI processes under LAM."
---

<p>mpitask – Monitor MPI processes under LAM.</p> <h2>SYNOPSIS</h2>
<pre><code>mpitask [-cdh] [-gps] [nodes] [processes]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Print communicator descriptions. See &quot;Communicators&quot;.</dd> 
<dt><b>-d</b></dt> 
<dd>Print datatype descriptions. See &quot;Datatypes&quot;.</dd> 
<dt><b>-gps</b></dt> 
<dd>Print process information in GPS format.</dd> 
<dt><b>-h</b></dt> 
<dd>Print useful information on this command.</dd>
</dl>
<p>The -c and -d options are mutually exclusive.</p> <h2>DESCRIPTION</h2>
<p>The <i>mpitask</i> command displays information on processes which are using MPI. One line is printed for each reported MPI process. With no processes or nodes explicitly specified on the command line, all MPI processes on all nodes are reported.</p>
<p>% mpitask</p>
<table> <tr> <td>TASK (G/L)</td> <td>FUNCTION</td> <td>PEER|ROOT</td> <td>TAG</td> <td>COMM</td> <td>COUNT</td> <td>DATATYPE</td> </tr> <tr> <td>0/0 trivial</td> <td>Ssend</td> <td>1/1</td> <td>123</td> <td>WORLD</td> <td>64</td> <td>INT</td> </tr> <tr> <td>1/1 trivial</td> <td>Recv</td> <td>0/0</td> <td>456</td> <td>WORLD</td> <td>64</td> <td>INT</td> </tr>
</table>
<p>For each process <i>mpitask</i> normally prints the following information:</p>
<dl> 
<dt>TASK</dt> 
<dd>an identification of the process - If the process is currently communicating, a `/' followed by the process's rank within the current communicator is also displayed. The executable name, if available, is also displayed. See &quot;MPI Process Identification&quot;.</dd> 
<dt>FUNCTION</dt> 
<dd>an abbreviated form of the function name if the process is blocked inside an MPI function - Otherwise one of the following execution states is printed:</dd>
</dl> <dl> 
<dt>running</dt> 
<dd>free to run on the underlying OS</dd> 
<dt>paused</dt> 
<dd>blocked on lam_kpause(2)</dd> 
<dt>stopped</dt> 
<dd>stopped by the LAM signal, LAM_SIGARREST - See doom(1).</dd> 
<dt>blocked</dt> 
<dd>blocked in a LAM function - In general this should be a transitory state. Further information on a LAM process's state can be obtained with state(1).</dd>
</dl> <dl> 
<dt>PEER|ROOT</dt> 
<dd>the source or destination of a point-to-point communication or the root process of certain collective communications, followed by a '/' and the process's rank within the current communicator -</dd> 
<dt>TAG</dt> 
<dd>the message tag, if any, which was specified as a parameter to the current MPI function</dd> 
<dt>COMM</dt> 
<dd>the communicator ID, if any, which was specified as a parameter to the current MPI function - Communicators used in collective calls are displayed with a * suffix. Further information on the communicator may be obtained with the -c option.</dd> 
<dt>COUNT</dt> 
<dd>the element count, if any, which was specified as a parameter to the current MPI function</dd> 
<dt>DATATYPE</dt> 
<dd>the element datatype, if any, which was specified as a parameter to the current MPI function - For intrinsic datatypes, a shortened version of the datatype name is displayed. For derived datatypes, a datatype label is displayed. Further information on the datatype may be obtained with the -d option.</dd>
</dl> <h3>MPI Process Identification</h3>
<p>By default, MPI processes are identified by their rank in MPI_COMM_WORLD. We refer to this rank more concisely as the &quot;global&quot; rank (G). The rank within the currently employed communicator is referred to as the &quot;local&quot; rank (L).</p>
<p>Since processes may be dynamically spawned (see MPIL_Spawn(2)) and since multiple concurrent MPI applications are allowed, it is possible for multiple MPI_COMM_WORLD communicators to coexist. In these situations, the global rank is no longer globally unique and the identification is ambiguous. Thus, LAM provides an alternate way of identifying MPI processes, the GPS (Global Positioning System). A process's GPS consists of the nodeid the process is running on and the process's LAM index on that node. It is displayed in <i>mpitask</i> as the pair nnode,iindex. If the -gps option is given then the GPS is substituted for the global rank (G).</p> <h3>Communicators</h3>
<p>If the -c option is given then information is no longer displayed in the horizontal format described above. Instead for each selected process currently using a communicator, the information from the TASK column, described above, is given followed by an expanded description of the communicator. This description includes the size of the communicator group(s) and the global identifiers of all members of the group(s).</p> <h3>Datatypes</h3>
<p>If the -d option is given then information is no longer displayed in the horizontal format described above. Instead for each selected process currently using a communicator, the information from the TASK column, described above, is given followed by the datatype's type map.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>mpitask</dt> 
<dd>Display the status of all MPI processes on all nodes.</dd> 
<dt>mpitask -c n0 i9</dt> 
<dd>Display the communicator (if any) of process index 9 on node 0.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If no MPI processes are found, only the title line is displayed.</p> <h2>BUGS</h2>
<p>Sometimes processes may be shown as blocked inside a non-blocking MPI function. This occurs when the process is blocked inside the MPI function on some internal LAM event. Such states are highly transitory.</p> <h2>SEE ALSO</h2>
<p>doom(1), libmpi(3), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), mpimsg(1), state(1), MPIL_Comm_id(2), MPIL_Type_id(2)</p>
