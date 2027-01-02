---
title: "NPopenmpi2(1)"
name: "npopenmpi2"
section: "1"
letter: "n"
url: "/docs/linux/man/1-npopenmpi2/"
description: "NetPIPE – Network Protocol Independent Performance Evaluator"
---

<p>NetPIPE – <i>Net</i><b>work</b> <i>P</i><b>rotocol</b> <i>I</i><b>ndependent</b> <i>P</i><b>erformance</b> <i>E</i><b>valuator</b></p>
 <h2>SYNOPSIS</h2>
<p>NPtcp [-h receiver_hostname] [-b TCP_buffer_sizes] [options]</p><p>mpirun [-machinefile hostlist] -np 2 NPmpi [-a] [-S] [-z] [options]</p><p>mpirun [-machinefile hostlist] -np 2 NPmpi2 [-f] [-g] [options]</p><p>NPpvm [options]</p><p>See the TESTING sections below for a more complete description of how to run NetPIPE in each environment. The OPTIONS section describes the general options available for all modules. See the README file from the tar-ball at http://www.scl.ameslab.gov/Projects/NetPIPE/ for documentation on the InfiniBand, GM, SHMEM, LAPI, and memcpy modules.</p><h2>DESCRIPTION</h2>
<p><b>NetPIPE</b> uses a simple series of ping-pong tests over a range of message sizes to provide a complete measure of the performance of a network. It bounces messages of increasing size between two processes, whether across a network or within an SMP system. Message sizes are chosen at regular intervals, and with slight perturbations, to provide a complete evaluation of the communication system. Each data point involves many ping-pong tests to provide an accurate timing. Latencies are calculated by dividing the round trip time in half for small messages ( less than 64 Bytes ).</p>
<p>The communication time for small messages is dominated by the overhead in the communication layers, meaning that the transmission is latency bound. For larger messages, the communication rate becomes bandwidth limited by some component in the communication subsystem (PCI bus, network card link, network switch).</p>
<p>These measurements can be done at the message-passing layer (MPI, MPI-2, and PVM) or at the native communications layers that that run upon (TCP/IP, GM for Myrinet cards, InfiniBand, SHMEM for the Cray T3E systems, and LAPI for IBM SP systems). Recent work is being aimed at measuring some internal system properties such as the memcpy module that measures the internal memory copy rates, or a disk module under development that measures the performance to various I/O devices.</p>
<p>Some uses for NetPIPE include:</p> <p>Comparing the latency and maximum throughput of various network cards.</p>
<p>Comparing the performance between different types of networks.</p>
<p>Looking for inefficiencies in the message-passing layer by comparing it to the native communication layer.</p>
<p>Optimizing the message-passing layer and tune OS and driver parameters for optimal performance of the communication subsystem.</p>
 <p><b>NetPIPE</b> is provided with many modules allowing it to interface with a wide variety of communication layers. It is fairly easy to write new interfaces for other reliable protocols by using the existing modules as examples.</p>

 <h2>TESTING TCP</h2>
<p>NPtcp can now be launched in two ways, by manually starting NPtcp on both systems or by using a nplaunch script. To manually start NPtcp, the NetPIPE receiver must be started first on the remote system using the command:</p>
<p>NPtcp [options]</p>
<p>then the primary transmitter is started on the local system with the command</p>
<p>NPtcp -h <i>receiver_hostname</i> [options]</p>
<p>Any options used must be the same on both sides.</p>
<p>The nplaunch script uses ssh to launch the remote receiver before starting the local transmitter. To use rsh, simply change the nplaunch script.</p>
<p>nplaunch NPtcp -h <i>receiver_hostname</i> [options]</p>
<p>The <b>-b</b><i> TCP_buffer_sizes</i> option sets the TCP socket buffer size, which can greatly influence the maximum throughput on some systems. A throughput graph that flattens out suddenly may be a sign of the performance being limited by the socket buffer sizes.</p>

 <h2>TESTING MPI and MPI-2</h2>
<p>Use of the MPI interface for NetPIPE depends on the MPI implementation being used. All will require the number of processes to be specified, usually with a <i>-np 2</i> argument. Clusters environments may require a list of the hosts being used when each job is run. Put the list of hosts in hostlist then, for OpenMPI, run NetPIPE using:</p>
<p>mpirun --hostfile <i>hostlist</i> -np 2 NPmpi [NetPIPE options]</p>
<p>For MPICH2 use instead:</p>
<p>mpirun -machinefile <i>hostlist</i> -np 2 NPmpi [NetPIPE options]</p>
<p>To test the 1-sided communications of the MPI-2 standard, compile using:</p>
<p><b>make mpi2</b></p>
<p>Running as described above and MPI will use 1-sided MPI_Put() calls in both directions, with each receiver blocking until the last byte has been overwritten before bouncing the message back. Use the <i>-f</i> option to force usage of a fence to block rather than an overwrite of the last byte. The <i>-g</i> option will use MP_Get() functions to transfer the data rather than MP_Put().</p>

 <h2>TESTING PVM</h2>
<p>Start the pvm system using:</p>
<p>pvm</p>
<p>and adding a second machine with the PVM command</p>
<p>add <i>receiver_hostname</i></p>
<p>Exit the PVM command line interface using quit, then run the PVM NetPIPE receiver on one system with the command:</p>
<p>NPpvm [options]</p>
<p>and run the TCP NetPIPE transmitter on the other system with the command:</p>
<p>NPpvm -h <i>receiver hostname</i> [options]</p>
<p>Any options used must be the same on both sides. The nplaunch script may also be used with NPpvm as described above for NPtcp.</p>
 <h2>TESTING METHODOLOGY</h2>
<p><b>NetPIPE</b> tests network performance by sending a number of messages at each block size, starting from the lower bound on the message sizes.</p>
<p>The message size is incremented until the upper bound on the message size is reached or the time to transmit a block exceeds one second, which ever occurs first. Message sizes are chosen at regular intervals, and for slight perturbations from them to provide a more complete evaluation of the communication subsystem.</p>
<p>The <b>NetPIPE</b> output file may be graphed using a program such as <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1).</b> The output file contains three columns: the number of bytes in the block, the transfer rate in bits per second, and the time to transfer the block (half the round-trip time). The first two columns are normally used to graph the throughput vs block size, while the third column provides the latency. For example, the <b>throughput versus block size</b> graph can be created by graphing bytes versus bits per second. Sample <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> commands for such a graph would be</p>
<p>set logscale x</p>
<p>plot &quot;np.out&quot;</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>asynchronous mode: prepost receives (MPI, IB modules)</dd> 
<dt><b>-b</b><i> <i>TCP_buffer_sizes</i></i></dt> 
<dd>Set the send and receive TCP buffer sizes (TCP module only).  </dd> 
<dt><b>-B</b></dt> 
<dd>Burst mode where all receives are preposted at once (MPI, IB modules).  </dd> 
<dt><b>-f</b></dt> 
<dd>Use a fence to block for completion (MPI2 module only).  </dd> 
<dt><b>-g</b></dt> 
<dd>Use MPI_Get() instead of MPI_Put() (MPI2 module only).  </dd> 
<dt><b>-h</b><i> <i>hostname</i></i></dt> 
<dd>Specify the name of the receiver host to connect to (TCP, PVM, IB, GM).  </dd> 
<dt><b>-I</b></dt> 
<dd>Invalidate cache to measure performance without cache effects (mostly affects IB and memcpy modules).  </dd> 
<dt><b>-i</b></dt> 
<dd>Do an integrity check instead of a performance evaluation.  </dd> 
<dt><b>-l</b><i> <i>starting_msg_size</i></i></dt> 
<dd>Specify the lower bound for the size of messages to be tested.</dd> 
<dt><b>-n</b><i> <i>nrepeats</i></i></dt> 
<dd>Set the number of repeats for each test to a constant. Otherwise, the number of repeats is chosen to provide an accurate timing for each test. Be very careful if specifying a low number so that the time for the ping-pong test exceeds the timer accuracy.  </dd> 
<dt><b>-O</b><i> <i>source_offset,dest_offset</i></i></dt> 
<dd>Specify the source and destination offsets of the buffers from perfect page alignment.</dd> 
<dt><b>-o</b><i> <i>output_filename</i></i></dt> 
<dd>Specify the output filename (default is np.out).  </dd> 
<dt><b>-p</b><i> <i>perturbation_size</i></i></dt> 
<dd>NetPIPE chooses the message sizes at regular intervals, increasing them exponentially from the lower boundary to the upper boundary. At each point, it also tests perturbations of 3 bytes above and 3 bytes below each test point to find idiosyncrasies in the system. This perturbation value can be changed using the <i>-p</i> option, or turned off using <i>-p</i> <i>0</i> <b>.</b>  </dd> 
<dt><b>-r</b></dt> 
<dd>This option resets the TCP sockets after every test (TCP module only). It is necessary for some streaming tests to get good measurements since the socket window size may otherwise collapse.  </dd> 
<dt><b>-s</b></dt> 
<dd>Set streaming mode where data is only transmitted in one direction.  </dd> 
<dt><b>-S</b></dt> 
<dd>Use synchronous sends (MPI module only).  </dd> 
<dt><b>-u</b><i> <i>upper_bound</i></i></dt> 
<dd>Specify the upper boundary to the size of message being tested. By default, NetPIPE will stop when the time to transmit a block exceeds one second.  </dd> 
<dt><b>-z</b></dt> 
<dd>Receive messages using MPI_ANY_SOURCE (MPI module only)  </dd> 
<dt><b>-2</b></dt> 
<dd>Set bi-directional mode where both sides send and receive at the same time (supported by most modules). You may need to use <i>-a</i> to choose asynchronous communications for MPI to avoid freeze-ups. For TCP, the maximum test size will be limited by the TCP buffer sizes.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>np.out</i></dt> 
<dd>Default output file for <b>NetPIPE</b>. Overridden by the <b>-o</b> option.  </dd>
</dl> <h2>AUTHOR</h2>
<p>The original NetPIPE core plus TCP and MPI modules were written by Quinn Snell, Armin Mikler, Guy Helmer, and John Gustafson. NetPIPE is currently being developed and maintained by Dave Turner with contributions from many students (Bogdan Vasiliu, Adam Oline, Xuehua Chen, and Brian Smith).</p>

<p>Send comments/bug-reports to: <i>&lt;netpipe@scl.ameslab.gov&gt;.</i></p>
<p>Additional information about <b>NetPIPE</b> can be found on the World Wide Web at <i>http://www.scl.ameslab.gov/Projects/NetPIPE/</i></p>
 <h2>BUGS</h2>
<p>As of version 3.6.1, there is a bug that causes NetPIPE to segfault on RedHat Enterprise systems. I will debug this as soon as I get access to a few such systems. -Dave Turner (turner@ameslab.gov)</p>
