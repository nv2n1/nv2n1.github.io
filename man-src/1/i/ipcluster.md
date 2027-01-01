---

title: "ipcluster(1)"
name: "ipcluster"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipcluster/"
description: "ipcluster – start an IPython cluster"
---

<p>ipcluster – start an IPython cluster</p> <h2>DESCRIPTION</h2>
<p>Start an IPython cluster for parallel computing.</p>
<p>An IPython cluster consists of 1 controller and 1 or more engines. This command automates the startup of these processes using a wide range of startup methods (SSH, local processes, PBS, mpiexec, SGE, LSF, HTCondor, Slurm, Windows HPC Server 2008). To start a cluster with 4 engines on your local host simply do 'ipcluster start <b>--n</b>=<i>4</i>'. For more complex usage you will typically do 'ipython profile create mycluster <b>--parallel</b>', then edit configuration files, followed by 'ipcluster start <b>--profile</b>=<i>mycluster</i> <b>--n</b>=<i>4</i>'.</p>
<p>Subcommands <b>-----------</b></p>
<p>Subcommands are launched as `ipcluster cmd [args]`. For information on using subcommand 'cmd', do: `ipcluster cmd <b>-h</b>`.</p>
<p><b>start</b></p>
<dl> 
 
<dd>Start an IPython cluster for parallel computing</dd> 
 
<dd>Start an ipython cluster by its profile name or cluster directory. Cluster directories contain configuration, log and security related files and are named using the convention 'profile_&lt;name&gt;' and should be creating using the 'start' subcommand of 'ipcluster'. If your cluster directory is in the cwd or the ipython directory, you can simply refer to it using its profile name, 'ipcluster start <b>--n</b>=<i>4</i> <b>--profile=</b>&lt;profile&gt;`, otherwise use the 'profile-dir' option.</dd>
</dl>
<p><b>stop</b></p>
<dl> 
 
<dd>Stop a running IPython cluster</dd> 
 
<dd>Stop a running ipython cluster by its profile name or cluster directory. Cluster directories are named using the convention 'profile_&lt;name&gt;'. If your cluster directory is in the cwd or the ipython directory, you can simply refer to it using its profile name, 'ipcluster stop <b>--profile=</b>&lt;profile&gt;`, otherwise use the '--profile-dir' option.</dd>
</dl>
<p><b>engines</b></p>
<dl> 
 
<dd>Start engines connected to an existing IPython cluster</dd> 
 
<dd>Start one or more engines to connect to an existing Cluster by profile name or cluster directory. Cluster directories contain configuration, log and security related files and are named using the convention 'profile_&lt;name&gt;' and should be creating using the 'start' subcommand of 'ipcluster'. If your cluster directory is in the cwd or the ipython directory, you can simply refer to it using its profile name, 'ipcluster engines <b>--n</b>=<i>4</i> <b>--profile=</b>&lt;profile&gt;`, otherwise use the 'profile-dir' option.</dd>
</dl>
<p>nbextension</p>
<dl> 
 
<dd>Enable/disable IPython clusters tab in Jupyter notebook</dd> 
 
<dd>for Jupyter Notebook &gt;= 4.2, you can use the new nbextension API:</dd> 
 
<dd>jupyter serverextension enable <b>--py</b> ipyparallel jupyter nbextension install <b>--py</b> ipyparallel jupyter nbextension enable <b>--py</b> ipyparallel</dd>
</dl>
<p>To see all available configurables, use <b>--help-all</b>.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>ipcluster start <b>--n</b>=<i>4</i> # start a 4 node cluster on localhost</dt> 
 
<dt>ipcluster start <b>-h</b> # show the help string for the start subcmd</dt> 
 
<dt>ipcluster stop <b>-h</b> # show the help string for the stop subcmd</dt> 
 
<dt>ipcluster engines <b>-h</b> # show the help string for the engines subcmd</dt> 

</dl>
