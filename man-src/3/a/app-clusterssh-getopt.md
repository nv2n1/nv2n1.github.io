---
title: "App::ClusterSSH::Getopt(3)"
name: "app-clusterssh-getopt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-getopt/"
description: "Object representing application configuration"
---

<p>Object representing application configuration</p> <h2>METHODS</h2>
<dl> 
<dt>$obj=ClusterSSH::Getopts-&gt;new ({ })</dt> 
<dd>Create a new object.</dd> 
<dt>$obj=ClusterSSH::Getopts-&gt;add_option ({ })</dt> 
<dd>Add extra options into the allowed set for parsing from the command line</dd> 
<dt>$obj=ClusterSSH::Getopts-&gt;add_common_options ({ })</dt> 
<dd>Add common options used by most calling scripts into the allowed set for parsing from the command line</dd> 
<dt>$obj=ClusterSSH::Getopts-&gt;add_common_session_options ({ })</dt> 
<dd>Add common session options used by most calling scripts into the allowed set for parsing from the command line</dd> 
<dt>$obj=ClusterSSH::Getopts-&gt;add_common_ssh_options ({ })</dt> 
<dd>Add common ssh options used by most calling scripts into the allowed set for parsing from the command line</dd> 
<dt>$obj-&gt;getopts</dt> 
<dd>Function to call after all options have been set up; creates methods to call for each option on the object, such as $obj-&gt;action, or $obj-&gt;username</dd> 
<dt>output(@)</dt> 
<dd>Simple helper func to print out pod lines with double returns</dd> 
<dt>help</dt> 
 
<dt>usage</dt> 
<dd>Functions to output help and usage instructions</dd>
</dl>
