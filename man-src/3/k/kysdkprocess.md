---
title: "KySdkProcess(3)"
name: "kysdkprocess"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkprocess/"
description: "KySdkProcess – D-Bus signal class for generating instantaneous detailed process information. Mainly used to generate CPU usage of a process, get memory usage rate of a process, get process status, get port number..."
---

<p>KySdkProcess – D-Bus signal class for generating instantaneous detailed process information. Mainly used to generate CPU usage of a process, get memory usage rate of a process, get process status, get port number occupied by a process, get process start time, get process running time, get CPU time of a process, get process Command, get process owner, get process information, and get D-Bus signals for all process information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>double getProcInfoCpuUsage (int pid) const Get CPU usage of a process double getProcInfoMemUsage (int pid) const Get memory usage rate of a process QString getProcInfoStatus (int pid) const Get process status int getProcInfoPort (int pid) const Get port number occupied by a process QString getProcInfoStartTime (int pid) const Get process start time QString getProcInfoRunningTime (int pid) const Get process running time QString getProcInfoCpuTime (int pid) const Get CPU time of a process QString getProcInfoCmd (int pid) const Get process Command QString getProcInfoUser (int pid) const Get process owner QStringList getProcInfo (const QString procName) const Get process information QStringList getAllProcInfo () const Get all process information</p><h2>Detailed Description</h2>
<p>D-Bus signal class for generating instantaneous detailed process information. Mainly used to generate CPU usage of a process, get memory usage rate of a process, get process status, get port number occupied by a process, get process start time, get process running time, get CPU time of a process, get process Command, get process owner, get process information, and get D-Bus signals for all process information.</p> <h2>Public Slots</h2> <h3>QStringList KySdkProcess::getAllProcInfo () const [slot]</h3>
<p>Get all process information</p>
<p><b>Returns</b></p>
<p>QStringList List of all processes' CPU usage, memory usage rate, status, port number occupation, start time, running time, CPU time, Command, and owner information</p> <h3>QStringList KySdkProcess::getProcInfo (const QString procName) const [slot]</h3>
<p>Get information of a specific process</p>
<p><b>Parameters</b></p>
<p><i>procName</i> Process name</p>
<p><b>Returns</b></p>
<p>QStringList List of process information including CPU usage, memory usage rate, status, port number occupation, start time, running time, CPU time, Command, and owner information</p> <h3>QString KySdkProcess::getProcInfoCmd (int pid) const [slot]</h3>
<p>Get Command of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>QString Process Command</p> <h3>QString KySdkProcess::getProcInfoCpuTime (int pid) const [slot]</h3>
<p>Get CPU time of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>QString Process CPU time</p> <h3>double KySdkProcess::getProcInfoCpuUsage (int pid) const [slot]</h3>
<p>Get CPU usage of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>double Process CPU usage</p> <h3>double KySdkProcess::getProcInfoMemUsage (int pid) const [slot]</h3>
<p>Get memory usage rate of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>double Process memory usage rate</p> <h3>int KySdkProcess::getProcInfoPort (int pid) const [slot]</h3>
<p>Get port number occupied by a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>int Port number used by the process</p> <h3>QString KySdkProcess::getProcInfoRunningTime (int pid) const [slot]</h3>
<p>Get running time of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>QString Process running time</p> <h3>QString KySdkProcess::getProcInfoStartTime (int pid) const [slot]</h3>
<p>Get start time of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>QString Process start time</p> <h3>QString KySdkProcess::getProcInfoStatus (int pid) const [slot]</h3>
<p>Get process status</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>QString Process status</p> <h3>QString KySdkProcess::getProcInfoUser (int pid) const [slot]</h3>
<p>Get owner of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>QString Process owner</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
