---
title: "specified(3)"
name: "specified"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specified/"
description: "specified(3f) – [ARGUMENTS:M_CLI2] return true if keyword was present on command line (LICENSE:PD)"
---

<p>specified(3f) – [ARGUMENTS:M_CLI2] return true if keyword was present on command line (LICENSE:PD)</p>
 <h2>SYNOPSIS</h2>
<pre><code>elemental impure function specified(name)
    character(len=*),intent(in) :: name
    logical :: specified</code></pre><h2>DESCRIPTION</h2>
<p>specified(3f) returns .true. if the specified keyword was present on the command line.</p>
<p>M_CLI2 intentionally does not have validators except for SPECIFIED(3f) and of course a check whether the input conforms to the type when requesting a value (with get_args(3f) or the convenience functions like inum(3f)).</p>
<p>Fortran already has powerful validation capabilities. Logical expressions <a href="/docs/linux/man/3-any/">ANY</a>(3f) and ALL(3f) are standard Fortran features which easily allow performing the common validations for command line arguments without having to learn any additional syntax or methods.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>NAME</b></dt> 
<dd>name of commandline argument to query the presence of. Long names should always be used.</dd>
</dl> <h2>RETURNS</h2>
<dl> 
<dt><b>SPECIFIED</b></dt> 
<dd>returns .TRUE. if specified NAME was present on the command line when the program was invoked.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample program:</p>

<pre>   program demo_specified
   use, intrinsic :: iso_fortran_env, only : &amp;
   &amp; stderr=&gt;ERROR_UNIT, stdin=&gt;INPUT_UNIT, stdout=&gt;OUTPUT_UNIT
   use M_CLI2,  only : set_args, igets, rgets, specified, sget, lget
   implicit none
   ! Define args
   integer,allocatable  :: ints(:)
   real,allocatable     :: floats(:)
   logical              :: flag
   character(len=:),allocatable :: color
   character(len=:),allocatable :: list(:)
   integer :: i
    call set_args('&amp;
       &amp; --color:c &quot;red&quot;       &amp;
       &amp; --flag:f F            &amp;
       &amp; --ints:i 1,10,11      &amp;
       &amp; --floats:T 12.3, 4.56 &amp;
       &amp; ')
    ints=igets('ints')
    floats=rgets('floats')
    flag=lget('flag')
    color=sget('color')
    write(*,*)'color=',color
    write(*,*)'flag=',flag
    write(*,*)'ints=',ints
    write(*,*)'floats=',floats
    write(*,*)'was -flag specified?',specified('flag')
    ! elemental
    write(*,*)specified(['floats','ints  '])
    ! If you want to know if groups of parameters were specified use
    ! ANY(3f) and ALL(3f)
    write(*,*)'ANY:',any(specified(['floats','ints  ']))
    write(*,*)'ALL:',all(specified(['floats','ints  ']))
    ! For mutually exclusive
    if (all(specified(['floats','ints  '])))then
        write(*,*)'You specified both names --ints and --floats'
    endif
    ! For required parameter
    if (.not.any(specified(['floats','ints  '])))then
        write(*,*)'You must specify --ints or --floats'
    endif
   ! check if all values are in range from 10 to 30 and even
   write(*,*)'are all numbers good?',all([ints &gt;= 10,ints &lt;= 30,(ints/2)*2 == ints])
   ! perhaps you want to check one value at a time
   do i=1,size(ints)
      write(*,*)ints(i),[ints(i) &gt;= 10,ints(i) &lt;= 30,(ints(i)/2)*2 == ints(i)]
      if(all([ints(i) &gt;= 10,ints(i) &lt;= 30,(ints(i)/2)*2 == ints(i)]) )then
         write(*,*)ints(i),'is an even number from 10 to 30 inclusive'
      else
         write(*,*)ints(i),'is not an even number from 10 to 30 inclusive'
      endif
   enddo
   list = [character(len=10) :: 'red','white','blue']
   if( any(color == list) )then
      write(*,*)color,'matches a value in the list'
   else
      write(*,*)color,'not in the list'
   endif
   if(size(ints).eq.3)then
      write(*,*)'ints(:) has expected number of values'
   else
      write(*,*)'ints(:) does not have expected number of values'
   endif
   end program demo_specified
</pre><p>Default output</p>
<pre> &gt; color=red
 &gt; flag= F
 &gt; ints=           1          10          11
 &gt; floats=   12.3000002       4.55999994
 &gt; was -flag specified? F
 &gt; F F
 &gt; ANY: F
 &gt; ALL: F
 &gt; You must specify --ints or --floats
 &gt;           1 F T F
 &gt;           1  is not an even number from 10 to 30 inclusive
 &gt;          10 T T T
 &gt;          10  is an even number from 10 to 30 inclusive
 &gt;          11 T T F
 &gt;          11  is not an even number from 10 to 30 inclusive
 &gt; red matches a value in the list
 &gt; ints(:) has expected number of values
</pre> <h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p>
