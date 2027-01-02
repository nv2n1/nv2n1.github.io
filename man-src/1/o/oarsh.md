---
title: "oarsh(1)"
name: "oarsh"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarsh/"
description: "oarsh – remote shell connector for OAR batch scheduler."
---

<p>oarsh – remote shell connector for OAR batch scheduler.</p>
<p>oarcp - oarsh companion to copy files from a node or to a node.</p> <h2>SYNOPSIS</h2>
<p>oarsh [OPTIONS] &lt;NODENAME&gt; [COMMAND]</p><p>oarcp [OPTIONS] [NODENAME:]&lt;PATHNAME&gt; [NODENAME:]&lt;PATHNAME&gt;</p><h2>DESCRIPTION</h2>
<p>Connect to a node from the job submission frontend of the cluster or any other node.</p> <h2>OPTIONS</h2>
<p>The <b>oarsh</b> mechanism uses <i>OpenSSH</i> client (the ssh command) under the hood to perform connections to remote hosts. Thus most of <i>OpenSSH</i> options can be used (but some are filtered out for security reasons).</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>OAR_JOB_ID</b></dt> 
<dd>If not using the job-key mechanism, the <b>OAR_JOB_ID</b> environment variable has to be set to give the jobid of the job to connect to on the remote node (a node can run several jobs at a same time). This is only required for connecting from outside the job (e.g. from the job submission frontend).</dd> 
<dt><b>OAR_JOB_KEY_FILE</b></dt> 
<dd>If using the job-key mechanism (see <b>oarsub</b> -k -e/-i), <b>oarsh</b> can use the job-key defined by the <b>OAR_JOB_KEY_FILE</b> environment variable to connect to job on the remote machine. That mechanism can allow one to connect to a job from a machine which is outside the OAR cluster the job belong to (e.g. in a grid of OAR clusters), given the job-key is available on that machine. NB: it is also possible to give the job-key using <b>oarsh</b> -i option.</dd> 
<dt><b>OAR_USER_CPUSET</b></dt> 
<dd>Setting the <b>OAR_USER_CPUSET</b> environment variable for <b>oarsh</b> allows running the process in the target node with a subset of the CPU set of the job. Expected format for <b>OAR_USER_CPUSET</b> is a list of , or + or space separated processing unit. The processing unit ids of the job can be shown using <b>oarprint</b> (<i>cpuset</i> property), or more generally with hwloc's <b>lstopo</b> command (physical PU). The <b>oarnodes</b> command also shows the <i>cpuset</i> resource property for every OAR resource.</dd> 
<dt><b>OAR_USER_GPUDEVICE</b></dt> 
<dd>If the GPU device mechanism is enabled in the OAR installation, setting the <b>OAR_USER_GPUDEVICE</b> environment variable for <b>oarsh</b> allows running the process in the target node with a subset of the GPU devices of the job. Expected format for <b>OAR_USER_GPUDEVICE</b> is a list of , or + or space separated Linux char devices (e.g.: <i>/dev/nvidia0</i>). The GPU devices of the job can be shown with using <b>oarprint</b> (<i>gpudevice</i> property). The <b>oarnodes</b> command also shows the <i>gpudevice</i> resource property for every OAR resource.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Connecting from within our job, from one node to another one (node23):</dt> 
<dd> <pre> oarsh node-23
    </pre> </dd> 
<dt>Connecting to a node (node23) of our job (Id: 4242) from the frontal of the cluster:</dt> 
<dd> <pre> OAR_JOB_ID=4242 oarsh node-23
    </pre> </dd> 
<dt>Connecting to a node (node23) of our job that was submitted using a job-key, possibly from anywhere:</dt> 
<dd> <pre> OAR_JOB_KEY_FILE=~/my_key oarsh node-23
    </pre> </dd> 
<dt>Same thing but using OpenSSH-like <i>-i</i> option:</dt> 
<dd> <pre> oarsh -i ~/my_key node-23
    </pre> </dd> 
<dt>Running a process on a subset of the CPU set of GPU devices of the job:</dt> 
<dd> <pre> OAR_USER_CPUSET=0,7 OAR_USER_GPUDEVICE=/dev/nvidia3 oarsh node-23
    </pre> </dd>
</dl> <h2>NOTES</h2>
<p><b>oarsh</b> inherits from most of OpenSSH capabilities (e.g. X11 forwarding). However, one feature which <b>oarsh</b> does break is the SSH Agent.</p>
<p>The user's OpenSSH configuration files (files in the <i>~/.ssh</i> directory) are not used by <b>oarsh</b>.</p>
<p>When a job is running alone on a whole host, it may be possible to simply use <b>ssh</b> instead of <b>oarsh</b> to connect to the host. This require OAR to be configured with the <b>pam_oar_adopt</b> mechanism.</p> <h2>SEE ALSO</h2>
<p><b>oarprint</b>(1), <b>oarnodes</b>(1), <b><a href="/docs/linux/man/1-lstopo/">lstopo</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>oarcp</b>(1), <b>oarsub</b>(1), <b>pam_oar_adopt</b>(8)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2025 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
