---
title: "stdfilesystemfile_status(3)"
name: "stdfilesystemfile_status"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdfilesystemfile_status/"
description: "std::filesystem::file_status - std::filesystem::file_status"
---

std::filesystem::file_status - std::filesystem::file_status

<h2>Synopsis</h2>

Defined in header &lt;filesystem&gt; 
class file_status; <i>(since C++17)</i> 
Stores information about the type and permissions of a file. 

<h2>Member functions</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;constructs a file_status object 
constructor <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assigns contents 
operator= <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;implicit destructor 
destructor <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;gets or sets the type of the file 
type <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;gets or sets the permissions of the file 
permissions <i>(public member function)</i>

<h2>See also</h2>

status determines file attributes 
symlink_status determines file attributes, checking the symlink target 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++17)</i> 
<i>(C++17)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;status of the file designated by this directory entry 
status symlink_status of the file designated by this directory entry 
symlink_status <i>(public member function of std::filesystem::directory_entry)</i> 
