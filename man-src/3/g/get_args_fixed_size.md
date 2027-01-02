---
title: "get_args_fixed_size(3)"
name: "get_args_fixed_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_args_fixed_size/"
description: "get_args_fixed_size(3f) – [ARGUMENTS:M_CLI2] return keyword values for fixed-size array when parsing command line arguments (LICENSE:PD)"
---

<p>get_args_fixed_size(3f) – [ARGUMENTS:M_CLI2] return keyword values for fixed-size array when parsing command line arguments (LICENSE:PD)</p>
 <h2>SYNOPSIS</h2>
<pre><code>subroutine get_args_fixed_size(name,value)
    character(len=*),intent(in) :: name
    [real|doubleprecision|integer|logical|complex] :: value(NNN)
       or
    character(len=MMM) :: value(NNN)
    character(len=*),intent(in),optional :: delimiters</code></pre><h2>DESCRIPTION</h2>
<p>get_args_fixed_size(3f) returns the value of keywords for fixed-size arrays after set_args(3f) has been called. On input on the command line all values of the array must be specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>NAME</b></dt> 
<dd>name of commandline argument to obtain the value of</dd> 
<dt><b>VALUE</b></dt> 
<dd>variable to hold returned values. The kind of the value is used to determine the type of returned value. Must be a fixed-size array. If type is CHARACTER the length must also be fixed.</dd> 
<dt><b>DELIMITERS</b></dt> 
<dd>By default the delimiter for array values are comma, colon, and whitespace. A string containing an alternate list of delimiter characters may be supplied.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample program:</p>

<pre>    program demo_get_args_fixed_size
    use M_CLI2,  only : set_args, get_args_fixed_size
    implicit none
    integer,parameter   :: dp=kind(0.0d0)
    ! DEFINE ARGS
    real                :: x(2)
    real(kind=dp)       :: y(2)
    integer             :: p(3)
    character(len=80)   :: title(1)
    logical             :: l(4), lbig(4)
    complex             :: cmp(2)
    ! DEFINE AND PARSE (TO SET INITIAL VALUES) COMMAND LINE
    !   o only quote strings
    !   o set all logical values to F or T.
    call set_args(' &amp;
       &amp; -x 10.0,20.0 &amp;
       &amp; -y 11.0,22.0 &amp;
       &amp; -p -1,-2,-3 &amp;
       &amp; --title &quot;my title&quot; &amp;
       &amp; -l F,T,F,T -L T,F,T,F  &amp;
       &amp; --cmp 111,222.0,333.0e0,4444 &amp;
       &amp; ')
    ! ASSIGN VALUES TO ELEMENTS
       call get_args_fixed_size('x',x)
       call get_args_fixed_size('y',y)
       call get_args_fixed_size('p',p)
       call get_args_fixed_size('title',title)
       call get_args_fixed_size('l',l)
       call get_args_fixed_size('L',lbig)
       call get_args_fixed_size('cmp',cmp)
    ! USE VALUES
       write(*,*)'x=',x
       write(*,*)'p=',p
       write(*,*)'title=',title
       write(*,*)'l=',l
       write(*,*)'L=',lbig
       write(*,*)'cmp=',cmp
    end program demo_get_args_fixed_size</pre><p>Results:</p><h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p>
