---
title: "xpa(7)"
name: "xpa"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpa/"
description: "XPA – Public Access to Data and Algorithms"
---

<p><b>XPA - Public Access to Data and Algorithms</b></p> <h2>SYNOPSIS</h2>
<pre><code>This document is the Table of Contents for XPA.</code></pre><h2>DESCRIPTION</h2>
<p>The XPA messaging system provides seamless communication between many kinds of Unix programs, including X programs and Tcl/Tk programs. It also provides an easy way for users to communicate with XPA-enabled programs by executing XPA client commands in the shell or by utilizing such commands in scripts. Because XPA works both at the programming level and the shell level, it is a powerful tool for unifying any analysis environment: users and programmers have great flexibility in choosing the best level or levels at which to access XPA services, and client access can be extended or modified easily at any time.</p>
<p>A program becomes an XPA-enabled server by defining named points of public access through which data and commands can be exchanged with other client programs (and users). Using standard TCP sockets as a transport mechanism, XPA supports both single-point and broadcast messaging to and from these servers. It supports direct communication between clients and servers, or indirect communication via an intermediate message bus emulation program. Host-based access control is implemented, as is as the ability to communicate with XPA servers across a network.</p>
<p>XPA implements a layered interface that is designed to be useful both to software developers and to users. The interface consists of a library of XPA client and server routines for use in C/C++ programs and a suite of high-level user programs built on top of these libraries. Using the XPA library, access points can be added to Tcl/Tk programs, Xt programs, or to Unix programs that use the XPA event loop or any event loop based on <i>select()</i>. Client access subroutines can be added to any Tcl/Tk, Xt, or Unix program. Client access also is supported at the command line via a suite of high-level programs.</p>
<p>Choose from the following topics:</p>
<ul> <li>Introduction to XPA [xpaintro(7)]</li> <li>Access Point Names and Templates [xpatemplate(7)]</li> <li>Getting Common Information About Access Points [xpacommon(7)]</li> <li>Communication Methods [xpamethod(7)]</li> <li>Communication Between Hosts [xpainet(7)]</li> <li>Distinguishing Users [xpausers(7)]</li> <li>XPA User Programs</li>
</ul> <ul> <li>xpaget: get data and info [<i>xpaget</i>(1)]</li> <li>xpaset: send data and info [<i>xpaset</i>(1)]</li> <li>xpainfo: send info alert [<i>xpainfo</i>(1)]</li> <li>xpaaccess: get access point info [<i>xpaaccess</i>(1)]</li> <li>xpamb: message bus emulation [<i>xpamb</i>(1)]</li> <li>xpans: the XPA name server [<i>xpans</i>(1)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>XPA Server Routines</dd>
</dl> <ul> <li>XPANew: define a new access point [<i>xpanew</i>(3)]</li> <li>XPACmdNew: define a new command access point [<i>xpacmdnew</i>(3)]</li> <li>XPACmdAdd: add a command [<i>xpacmdadd</i>(3)]</li> <li>XPACmdDel: delete a command [<i>xpacmddel</i>(3)]</li> <li>XPAInfoNew: define an info access point [<i>xpainfonew</i>(3)]</li> <li>XPAFree: free an access point [<i>xpafree</i>(3)]</li> <li>XPAMainLoop: event loop for select server [<i>xpamainloop</i>(3)]</li> <li>XPAPoll: poll for XPA events [<i>xpapoll</i>(3)]</li> <li>XPACleanup: release reserved XPA memory [<i>xpacleanup</i>(3)]</li> <li>XPA Server Macros: accessing structure internals [<i>xpamacros</i>(3)]</li> <li>XPA Race Conditions: how to avoid them [<i>xparace</i>(3)]</li> <li>XPA Out of Memory (OOM) errors [<i>xpaoom</i>(3)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>XPA Client Routines</dd>
</dl> <ul> <li>XPAOpen: open a persistent client connection [<i>xpaopen</i>(3)]</li> <li>XPAClose: close persistent client connection [<i>xpaclose</i>(3)]</li> <li>XPAGet: get data [<i>xpaget</i>(3)]</li> <li>XPASet: send data or commands [<i>xpaset</i>(3)]</li> <li>XPAInfo: send an info alert [<i>xpainfo</i>(3)]</li> <li>XPAGetFd: get data and write to an fd [<i>xpagetfd</i>(3)]</li> <li>XPASetFd: read data from and fd and send [<i>xpasetfd</i>(3)]</li> <li>XPANSLookup: look up an access point [<i>xpanslookup</i>(3)]</li> <li>XPAAccess: get access info [<i>xpaaccess</i>(3)]</li> <li>The XPA/Xt Interface: Xt interface to XPA [xpaxt(7)]</li> <li>The XPA/Tcl Interface: Tcl interface to XPA [xpa(3tcl)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Tailoring the XPA Environment</dd>
</dl> <ul> <li>Environment Variables [xpaenv(7)]</li> <li>Access Control [xpaacl(7)]</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Miscellaneous</dd>
</dl> <ul> <li>Where to Find Example/Test Code</li> <li>User Changes Between XPA 1.0 and 2.0</li> <li>API Changes Between XPA 1.0 and 2.0</li> <li>What Does XPA Stand For, Anyway?</li>
</ul>
