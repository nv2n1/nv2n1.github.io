---
title: "kysdk_Process(3)"
name: "kysdk_process"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_process/"
description: "kysdk.Process – Get instantaneous detailed information of a process. Mainly used to get CPU usage of a process, get memory usage rate of a process, get process status, get port number occupied by a process, get..."
---

<p>kysdk.Process – Get instantaneous detailed information of a process. Mainly used to get CPU usage of a process, get memory usage rate of a process, get process status, get port number occupied by a process, get process start time, get process running time, get CPU time of a process, get Command of a process, get owner of a process, get information of a process, and get all process information.</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getProcInfoCpuUsage (self, pid) Get CPU usage of a process def getProcInfoMemUsage (self, pid) Get memory usage rate of a process def getProcInfoStatus (self, pid) Get process status def getProcInfoPort (self, pid) Get port number occupied by a process def getProcInfoStartTime (self, pid) Get process start time def getProcInfoRunningTime (self, pid) Get process running time def getProcInfoCpuTime (self, pid) Get CPU time of a process def getProcInfoCmd (self, pid) Get Command of a process def getProcInfoUser (self, pid) Get owner of a process def getProcInfo (self, process_name) Get information of a process def getAllProcInfo (self) Get all process information</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>Get instantaneous detailed information of a process. Mainly used to get CPU usage of a process, get memory usage rate of a process, get process status, get port number occupied by a process, get process start time, get process running time, get CPU time of a process, get Command of a process, get owner of a process, get information of a process, and get all process information.</p>
 <h2>Member Function Documentation</h2> <h3>def kysdk.Process.getAllProcInfo ( self)</h3>
<p>Get all process information</p>
<p><b>Returns</b></p>
<p>List of all processes' CPU usage, memory usage rate, status, port number occupation, start time, running time, CPU time, Command, and owner information</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfo ( self, process_name)</h3>
<p>Get information of a process</p>
<p><b>Parameters</b></p>
<p><i>process_name</i> Process name</p>
<p><b>Returns</b></p>
<p>List of process information including CPU usage, memory usage rate, status, port number occupation, start time, running time, CPU time, Command, and owner information</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoCmd ( self, pid)</h3>
<p>Get Command of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process Command</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoCpuTime ( self, pid)</h3>
<p>Get CPU time of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process CPU time</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoCpuUsage ( self, pid)</h3>
<p>Get CPU usage of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process CPU usage</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoMemUsage ( self, pid)</h3>
<p>Get memory usage rate of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process memory usage rate</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoPort ( self, pid)</h3>
<p>Get port number occupied by a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Port number used by the process</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoRunningTime ( self, pid)</h3>
<p>Get running time of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process running time</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoStartTime ( self, pid)</h3>
<p>Get start time of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process start time</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoStatus ( self, pid)</h3>
<p>Get process status</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process status</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Process.getProcInfoUser ( self, pid)</h3>
<p>Get owner of a process</p>
<p><b>Parameters</b></p>
<p><i>pid</i> Process ID</p>
<p><b>Returns</b></p>
<p>Process owner</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
