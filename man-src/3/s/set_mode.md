---
title: "set_mode(3)"
name: "set_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_mode/"
description: "set_mode(3f) – [ARGUMENTS:M_CLI2] turn on optional modes (LICENSE:PD)"
---

<p>set_mode(3f) – [ARGUMENTS:M_CLI2] turn on optional modes (LICENSE:PD)</p>
 <h2>SYNOPSIS</h2>
<pre><code>subroutine set_mode(key,mode)
    character(len=*),intent(in) :: key
    logical,intent(in),optional :: mode</code></pre><h2>DESCRIPTION</h2>
<p>Allow optional behaviors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>KEY</b></dt> 
<dd>name of option</dd>
</dl>
<p>The following values are allowed:</p>
<ul> <li>response_file - enable use of response file</li> <li>ignorecase - ignore case in long key names. So the user does not have to remember if the option is <b>--IgnoreCase</b> or <b>--ignorecase</b> or <b>--ignoreCase</b></li> <li>underdash - treat dash in keyword as an underscore. So the user should not have to remember if the option is <b>--ignore_case</b> or <b>--ignore-case</b>.</li> <li>strict - allow Boolean keys to be bundled, but requires a single dash prefix be used for short key names and long names must be prefixed with two dashes.</li> <li>lastonly - when multiple keywords occur keep the rightmost value specified instead of appending the values together.</li>
</ul>
<dl> 
<dt><b>MODE</b></dt> 
<dd>set to .true. to activate the optional mode. Set to .false. to deactivate the mode. It is .true. by default.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample program:</p>

<pre>   program demo_set_mode
   use M_CLI2,  only : set_args, lget, set_mode
   implicit none
   character(len=*),parameter :: all='(*(g0))'
      !
      ! enable use of response files
      call set_mode('response_file')
      !
      ! Any dash in a keyword is treated as an underscore
      call set_mode('underdash')
      !
      ! The case of long keywords are ignored.
      ! Values and short names remain case-sensitive
      call set_mode('ignorecase')
      !
      ! short single-character boolean keys may be bundled
      ! but it is required that a single dash is used for
      ! short keys and a double dash for long keywords.
      call set_mode('strict')
      !
      call set_args(' --switch_X:X F --switch-Y:Y F --ox:O F -t F -x F -o F')
      !
      print all,'--switch_X or -X ... ',lget('switch_X')
      print all,'--switch_Y or -Y ... ',lget('switch_Y')
      print all,'--ox or -O       ... ',lget('ox')
      print all,'-o               ... ',lget('o')
      print all,'-x               ... ',lget('x')
      print all,'-t               ... ',lget('t')
   end program demo_set_mode
</pre> <h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p>
