---
title: "int6ktest(1)"
name: "int6ktest"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6ktest/"
description: "int6ktest – Qualcomm Atheros Test Applet Loader"
---

<p>int6ktest – Qualcomm Atheros Test Applet Loader</p>
 <h2>SYNOPSIS</h2>
<pre><code>int6ktest [options] [file] [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Download and execute one or more test applets on the local powerline device. An applet is a small firmware image that can be started by the bootloader and that returns to the bootloader when done.</p>

<p>An Atheros image file can contain one or more firmware images. Each image is preceded by a header that specifies the image size, load address and start address. <b>int6ktest</b> sequentially dowloads and executes each image found in each image file specified as a command line argument. It waits for each image to complete before it will download and execute the next image. The program terminates once all images in all image files have been executed or some image fails to complete within 60 seconds.</p>

<p>Most applets return to the Bootloader on successful completion so that another applet can be downloaded and executed. This allows applet chains to be executed using one command. A chain may consist of one image file containing many applets or several image files containing one applet each or any combination. The chain will break, after a timeout, if any applet in the chain fails to return to the Bootloader.</p>

<p>The toolkit contains a set of useful applets in folder <b>applets</b>. Most, if not all, are as single applet image files. Program <b>chknvm</b> can be used to inspect image files and programs <b>nvmmerge</b> and <b>nvmsplit</b> can be used to assemble and disassemble multi-applet image files. This allows custom applet chains to be created and kept together in one file. The number and quality of available applets will probably increase with time.</p>

<p>Users should take the time to understand the applets they attempt to execute or confusion may result. Each applet should have an associated man page to explain what it does and how it works. Most applets execute and return to the bootloader within seconds but some loop indefinitely or stop on failure. Newer applets print test progress and outcomes on the console but older applets merely flash device LEDs to indicate test progress and outcomes.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>COMMENTS</h2>
<p>This program is an alternative to program <b>amptest</b> but is deprecated. In the future, applet designers should develop applets for <b>amptest</b> instead of this program.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c </b><i>count</i></dt> 
<dd>The number of times the program will poll the device before declaring an event failure. The program will wait a fixed period of time between each poll attempt. Overall wait time is <b>count/frequency</b> where count can be modified using option <b>-c</b>. Overall wait time is always approximate since operating system overhead and latency are not taken into account. The default count is <b>60</b>.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i</b> <i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>l</b></dt> 
<dd>Sequentially execute and re-execute all applets in all files on the command line until the program is terminated with <b>^C</b>.  </dd> 
<dt>-<b>p </b><i>frequency</i></dt> 
<dd>The polling frequency expressed in polls-per-second. For example, 1 means one poll per second and 10 means ten polls per second. Overall wait time is <b>count/frequency</b> where count may be modified using option <b>-c</b>. Overall wait time is always approximate since operating system overhead and latency are not taken into account. The default frequency is <b>5</b>.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses normal progress and status messages.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. Specifically, this option prints incoming and outgoing frames in hexadecimal format on stdout. Output can be directed to a text file for analysis.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Cause the program to exit on the first error instead of moving on to the next applet. Error exits return a non-zero value to the shell.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an Atheros image file. The image file may contain one or more images. Each image will be downloaded and executed in turn until all images are executed or an image fails to return the device to the Bootloader within 1 hour for some reason.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example sequentially downloads then executes each image in file <b>abc.nvm</b> in turn. Each image must complete and return to the bootloader before the next one downloads. Observe that no device address is needed because Atheros powerline devices all use address 00:b0:52:00:00:01 when in bootloader mode.</p>

<p> <br/> # int6ktest abc.nvm</p>

<p>The following example will sequentially download and execute the images in each file <b>abc.nvm</b>, <b>def.nvm</b> and <b>ghi.nvm</b> in turn.</p>

<p> <br/> # int6ktest abc.nvm def.nvm ghi.nvm</p>
 <h2>DISCLAIMER</h2>
<p>Atheros image file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change file structure or content in future firmware releases without any obligation to notify or compensate users of this program. This program is reserved for use by Atheros Field Engineers. Use of this program may void some contractual obligations made by Atheros.</p>
 <h2>SEE ALSO</h2>
<p><b>chknvm</b>(<b>1</b>), <b>chknvm2</b>(<b>1</b>), <b>amptest</b>(<b>1</b>), <b>nvmsplit</b>(<b>1</b>), <b>nvmmerge</b>(<b>1</b>), <b>plctest</b>(<b>1</b>), <b>setnvm</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
