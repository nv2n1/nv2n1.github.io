---
title: "mpiexec.mpich(1)"
name: "mpiexec-mpich"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpiexec-mpich/"
description: "mpiexec – Run an MPI program"
---

<p>mpiexec – Run an MPI program</p> <h2>SYNOPSIS</h2>
<pre><code>
mpiexec args executable pgmargs [ : args executable pgmargs ... ]</code></pre><p>where args are command line arguments for mpiexec (see below), executable is the name of an executable MPI program, and pgmargs are command line arguments for the executable. Multiple executables can be specified by using the colon notation (for MPMD - Multiple Program Multiple Data applications). For example, the following command will run the MPI program a.out on 4 processes:</p><pre><code>mpiexec -n 4 a.out</code></pre><p>The MPI standard suggests the following arguments and their meanings:</p><dl> 
<dt><b>-n &lt;np&gt;</b></dt> 
<dd>- Specify the number of processes to use</dd> 
<dt><b>-host &lt;hostname&gt;</b></dt> 
<dd>- Name of host on which to run processes</dd> 
<dt><b>-wdir &lt;working directory&gt;</b></dt> 
<dd>- cd to this one <b>before</b> running executable</dd> 
<dt><b>-configfile &lt;name&gt;</b></dt> 
<dd>- file containing command-line options. The lines are of the form separated by the colons in the commandline form: mpiexec {&lt;option arguments&gt;} : {...} : {...} : ... : {...} Lines beginning with <i>#</i> are comments, and lines may be continued by terminating the partial line with <i> </i>.  <p>The following options are reserved by the MPI standard, but they are not supported by MPICH (hydra):</p>  </dd> 
<dt><b>-arch &lt;architecture name&gt;</b></dt> 
<dd>- Pick hosts with this architecture type</dd> 
<dt><b>-path &lt;pathlist&gt;</b></dt> 
<dd>- use this to find the executable</dd> 
<dt><b>-soft &lt;triplets&gt;</b></dt> 
<dd>- comma separated triplets that specify requested numbers of processes (see the MPI-2 specification for more details)</dd> 
<dt><b>-file &lt;name&gt;</b></dt> 
<dd>- implementation-defined specification file <p>Additional arguments that are specific to the MPICH implementation are discussed below.</p> <p>The colon character ( <i>:</i> ) may be used to separate different executables for MPMD (multiple program multiple data) programming. For example, to run the program <i>ocean</i> on 4 processes and <i>air</i> on 8 processes, use:</p>  <pre>mpiexec -n 4 ocean : -n 8 air</pre>    </dd>
</dl><h2>MPICH-SPECIFIC ARGUMENTS</h2>
<p>MPICH implements a few process managers. Here we list a general set of arguments that many of the implementations support. More detailed options that are supported by a particular implementation, e.g. hydra, are available via:</p>
<pre>mpiexec -h</pre>

<p>Many of the implementations of process managers in MPICH support the following arguments to <i>mpiexec</i> :</p>

<dl> 
<dt><b>-np &lt;num&gt;</b></dt> 
<dd>- A synonym for the standard <i>-n</i> argument</dd> 
<dt><b>-env &lt;name&gt; &lt;value&gt;</b></dt> 
<dd>- Set the environment variable <i>&lt;name&gt;</i> to <i>&lt;value&gt;</i> for the processes being run by <i>mpiexec</i>  </dd> 
<dt><b>-envnone</b></dt> 
<dd>- Pass no environment variables (other than ones specified with other <i>-env</i> or <i>-genv</i> arguments) to the processes being run by <i>mpiexec</i> . <p>By default, all environment variables are provided to each MPI process (rationale: principle of least surprise for the user)</p> </dd> 
<dt><b>-envlist &lt;list&gt;</b></dt> 
<dd>- Pass the listed environment variables (names separated by commas), with their current values, to the processes being run by <i>mpiexec</i> .  </dd> 
<dt><b>-genv &lt;name&gt; &lt;value&gt;</b></dt> 
<dd>- The <i>-genv</i> options have the same meaning as their corresponding <i>-env</i> version, except they apply to all executables, not just the current executable (in the case that the colon syntax is used to specify multiple executables).</dd> 
<dt><b>-genvnone</b></dt> 
<dd>- Like <i>-envnone</i> , but for all executables</dd> 
<dt><b>-genvlist &lt;list&gt;</b></dt> 
<dd>- Like <i>-envlist</i> , but for all executables</dd> 
<dt><b>-usize &lt;n&gt;</b></dt> 
<dd>- Specify the value returned for the value of the attribute <i>MPI_UNIVERSE_SIZE</i> .  </dd> 
<dt><b>-l</b></dt> 
<dd>- Label standard out and standard error ( <i>stdout</i> and <i>stderr</i> ) with the rank of the process</dd> 
<dt><b>-maxtime &lt;n&gt;</b></dt> 
<dd>- Set a timelimit of <i>&lt;n&gt;</i> seconds.</dd> 
<dt><b>-exitinfo</b></dt> 
<dd>- Provide more information on the reason each process exited if there is an abnormal exit  </dd>
</dl> <h2>ENVIRONMENT VARIABLES FOR MPIEXEC</h2>
<p>The following environment variables are understood by some versions of <i>mpiexec</i> . The command line arguments have priority over these; that is, if both the environment variable and command line argument are used, the value specified by the command line argument is used.</p>

<dl> 
<dt><b>MPIEXEC_TIMEOUT</b></dt> 
<dd>- Maximum running time in seconds. <i>mpiexec</i> will terminate MPI programs that take longer than the value specified by <i>MPIEXEC_TIMEOUT</i> .  </dd> 
<dt><b>MPIEXEC_UNIVERSE_SIZE</b></dt> 
<dd>- Set the universe size</dd> 
<dt><b>MPIEXEC_PORT_RANGE</b></dt> 
<dd>- Set the range of ports that <i>mpiexec</i> will use in communicating with the processes that it starts. The format of this is <i>&lt;low&gt;:&lt;high&gt;</i> . For example, to specify any port between 10000 and 10100, use <i>10000:10100</i> .  </dd> 
<dt><b>MPICH_PORT_RANGE</b></dt> 
<dd>- Has the same meaning as <i>MPIEXEC_PORT_RANGE</i> and is used if <i>MPIEXEC_PORT_RANGE</i> is not set.  </dd>
</dl> <h2>RETURN STATUS</h2>
<p><i>mpiexec</i> returns the maximum of the exit status values of all of the processes created by <i>mpiexec</i> .</p>

 <h2>LOCATION</h2>
<p>/var/tmp/vc8XKeIJUJ/mpich-5.0.1/src/pm/hydra/mansrc/mpiexec.txt</p>
