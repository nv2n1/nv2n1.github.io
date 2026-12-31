---
title: "gm-jobs(8)"
name: "gm-jobs"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gm-jobs/"
description: "gm-jobs – displays information and manages current jobs handled by ARC middleware"
---

<p>gm-jobs – displays information and manages current jobs handled by ARC middleware</p>

 <h2>DESCRIPTION</h2>
<p><b>gm-jobs</b> displays information related to jobs handled by locally running ARC middleware service A-REX. Different kind of information may be selected by using various options. This utility also can perform simple management operations - currently cancel processing of specific jobs and remove them. Default behavior is to print minimal information about all jobs currently handled by A-REX and some statistics.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gm-jobs [OPTION...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help for available options</dd> 
<dt><b>-l, --longlist</b></dt> 
<dd>display more information about each job</dd> 
<dt><b>-c, --conffile=file</b></dt> 
<dd>use specified configuration file</dd> 
<dt><b>-d, --controldir=dir</b></dt> 
<dd>read information from specified control directory</dd> 
<dt><b>-s, --showshares</b></dt> 
<dd>print summary of jobs in each transfer share. Shows for input (preparing) and output (finishing) files the number of files being copied and the number queued per transfer share</dd> 
<dt><b>-J, --notshowjobs</b></dt> 
<dd>do not print list of jobs (printed by default)</dd> 
<dt><b>-S, --notshowstates</b></dt> 
<dd>do not print number of jobs in each state (printed by default)</dd> 
<dt><b>-w, --showservice</b></dt> 
<dd>print state of the service</dd> 
<dt><b>-f, --filteruser=dn</b></dt> 
<dd>show only jobs of user(s) with specified subject name(s)</dd> 
<dt><b>-k, --killjob=id</b></dt> 
<dd>request to cancel job(s) with specified ID(s)</dd> 
<dt><b>-K, --killuser=dn</b></dt> 
<dd>request to cancel jobs belonging to user(s) with specified subject name(s)</dd> 
<dt><b>-r, --remjob=id</b></dt> 
<dd>request to clean job(s) with specified ID(s)</dd> 
<dt><b>-R, --remuser=dn</b></dt> 
<dd>request to clean jobs belonging to user(s) with specified subject name(s)</dd> 
<dt><b>-j, --filterjob=id</b></dt> 
<dd>show only jobs with specified ID(s)</dd> 
<dt><b>-e, --listdelegs</b></dt> 
<dd>print list of available delegation IDs</dd> 
<dt><b>-E, --showdeleg=id</b></dt> 
<dd>print delegation token of specified ID(s)  </dd>
</dl> <h2>AUTHOR</h2>
<p>Aleksandr Konstantinov &lt;aleksandr dot konstantinov at fys dot uio dot no&gt;</p>
