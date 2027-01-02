---
title: "get_args_fixed_length(3)"
name: "get_args_fixed_length"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_args_fixed_length/"
description: "get_args_fixed_length(3f) – [ARGUMENTS:M_CLI2] return keyword values for fixed-length string when parsing command line (LICENSE:PD)"
---

<p>get_args_fixed_length(3f) – [ARGUMENTS:M_CLI2] return keyword values for fixed-length string when parsing command line (LICENSE:PD)</p>
 <h2>SYNOPSIS</h2>
<pre><code>subroutine get_args_fixed_length(name,value)
    character(len=*),intent(in)  :: name
    character(len=:),allocatable :: value
    character(len=*),intent(in),optional :: delimiters</code></pre><h2>DESCRIPTION</h2>
<p>get_args_fixed_length(3f) returns the value of a string keyword when the string value is a fixed-length CHARACTER variable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>NAME</b></dt> 
<dd>name of commandline argument to obtain the value of</dd> 
<dt><b>VALUE</b></dt> 
<dd>variable to hold returned value. Must be a fixed-length CHARACTER variable.</dd> 
<dt><b>DELIMITERS</b></dt> 
<dd>By default the delimiter for array values are comma, colon, and whitespace. A string containing an alternate list of delimiter characters may be supplied.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample program:</p>

<pre>    program demo_get_args_fixed_length
    use M_CLI2,  only : set_args, get_args_fixed_length
    implicit none
     ! Define args
    character(len=80)   :: title
     ! Parse command line
    call set_args(' --title &quot;my title&quot; ')
     ! Assign values to variables
    call get_args_fixed_length('title',title)
     ! Use values
    write(*,*)'title=',title
    end program demo_get_args_fixed_length
</pre> <h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p>
