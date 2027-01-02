---
title: "M_CLI2(3)"
name: "m_cli2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m_cli2/"
description: "M_CLI2(3fm) – [ARGUMENTS::M_CLI2::INTRO] command line argument parsing using a prototype command (LICENSE:PD)"
---

<p>M_CLI2(3fm) – [ARGUMENTS::M_CLI2::INTRO] command line argument parsing using a prototype command (LICENSE:PD)</p> <h2>SYNOPSIS</h2>
<p>Available procedures and variables:</p><pre><code>     ! basic procedures
     use M_CLI2, only : set_args, get_args, specified, set_mode
     ! convenience functions
     use M_CLI2, only : dget, iget, lget, rget, sget, cget
     use M_CLI2, only : dgets, igets, lgets, rgets, sgets, cgets
     ! variables
     use M_CLI2, only : unnamed, remaining, args
     ! working with non-allocatable strings and arrays
     use M_CLI2, only : get_args_fixed_length, get_args_fixed_size
     ! special function for creating subcommands
     use M_CLI2, only : get_subcommand(3f)</code></pre><h2>DESCRIPTION</h2>
<p>The M_CLI2 module cracks a Unix-style command line.</p>
<p>Typically one call to SET_ARGS(3f) is made to define the command arguments, set default values and parse the command line. Then a call is made to the convenience procedures or GET_ARGS(3f) proper for each command keyword to obtain the argument values.</p>
<p>Detailed descriptions of each procedure and example programs are included.</p> <h2>EXAMPLE</h2>
<p>Sample minimal program which may be called in various ways:</p>

<pre>    mimimal -x 100.3 -y 3.0e4
    mimimal --xvalue=300 --debug
    mimimal --yvalue 400
    mimimal -x 10 file1 file2 file3
</pre><p>Program example:</p>
<pre>    program minimal
    use M_CLI2,  only : set_args, lget, rget, sgets
    implicit none
    real    :: x, y
    integer :: i
    character(len=:),allocatable :: filenames(:)
       ! define and crack command line
       call set_args(' --yvalue:y 0.0 --xvalue:x 0.0 --debug F')
       ! get values
       x=rget('xvalue')
       y=rget('yvalue')
       if(lget('debug'))then
          write(*,*)'X=',x
          write(*,*)'Y=',y
          write(*,*)'ATAN2(Y,X)=',atan2(x=x,y=y)
       else
          write(*,*)atan2(x=x,y=y)
       endif
       filenames=sgets() ! sget with no name gets &quot;unnamed&quot; values
       if(size(filenames) &gt; 0)then
          write(*,'(g0)')'filenames:'
          write(*,'(i6.6,3a)')(i,'[',filenames(i),']',i=1,size(filenames))
       endif
    end program minimal
</pre><p>Sample program using get_args() and variants</p>
<pre>    program demo_M_CLI2
    use M_CLI2,  only : set_args, get_args
    use M_CLI2,  only : filenames=&gt;unnamed
    use M_CLI2,  only : get_args_fixed_length, get_args_fixed_size
    implicit none
    integer                      :: i
    integer,parameter            :: dp=kind(0.0d0)
     !
     ! Define ARGS
    real                         :: x, y, z
    logical                      :: l, lbig
    character(len=40)            :: label    ! FIXED LENGTH
    real(kind=dp),allocatable    :: point(:)
    logical,allocatable          :: logicals(:)
    character(len=:),allocatable :: title    ! VARIABLE LENGTH
    real                         :: p(3)     ! FIXED SIZE
    logical                      :: logi(3)  ! FIXED SIZE
     !
     ! DEFINE AND PARSE (TO SET INITIAL VALUES) COMMAND LINE
     !   o set a value for all keywords.
     !   o double-quote strings, strings must be at least one space
     !     because adjacent double-quotes designate a double-quote
     !     in the value.
     !   o set all logical values to F
     !   o numeric values support an &quot;e&quot; or &quot;E&quot; exponent
     !   o for lists delimit with a comma, colon, or space
    call set_args('                         &amp;
            &amp; -x 1 -y 2 -z 3                &amp;
            &amp; -p -1 -2 -3                   &amp;
            &amp; --point 11.11, 22.22, 33.33e0 &amp;
            &amp; --title &quot;my title&quot; -l F -L F  &amp;
            &amp; --logicals  F F F F F         &amp;
            &amp; --logi F T F                  &amp;
            &amp; --label &quot; &quot; &amp;
            ! note space between quotes is required
            &amp; ')
     ! Assign values to elements using G_ARGS(3f).
     ! non-allocatable scalars can be done up to twenty per call
    call get_args('x',x, 'y',y, 'z',z, 'l',l, 'L',lbig)
     ! As a convenience multiple pairs of keywords and variables may be
     ! specified if and only if all the values are scalars and the CHARACTER
     ! variables are fixed-length or pre-allocated.
     !
     ! After SET_ARGS(3f) has parsed the command line
     ! GET_ARGS(3f) retrieves the value of keywords accept for
     ! two special cases. For fixed-length CHARACTER variables
     ! see GET_ARGS_FIXED_LENGTH(3f). For fixed-size arrays see
     ! GET_ARGS_FIXED_SIZE(3f).
     !
     ! allocatables should be done one at a time
    call get_args('title',title) ! allocatable string
    call get_args('point',point) ! allocatable arrays
    call get_args('logicals',logicals)
     !
     ! less commonly ...
     ! for fixed-length strings
    call get_args_fixed_length('label',label)
     ! for non-allocatable arrays
    call get_args_fixed_size('p',p)
    call get_args_fixed_size('logi',logi)
     !
     ! all done parsing, use values
    write(*,*)'x=',x, 'y=',y, 'z=',z, x+y+z
    write(*,*)'p=',p
    write(*,*)'point=',point
    write(*,*)'title=',title
    write(*,*)'label=',label
    write(*,*)'l=',l
    write(*,*)'L=',lbig
    write(*,*)'logicals=',logicals
    write(*,*)'logi=',logi
     !
     ! unnamed strings
     !
    if(size(filenames) &gt; 0)then
       write(*,'(i6.6,3a)')(i,'[',filenames(i),']',i=1,size(filenames))
    endif
     !
    end program demo_M_CLI2
</pre> <h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p> <h2>SEE ALSO</h2>
<ul> <li>get_args(3f)</li> <li>get_args_fixed_size(3f)</li> <li>get_args_fixed_length(3f)</li> <li>get_subcommand(3f)</li> <li>set_mode(3f)</li> <li>specified(3f)</li>
</ul><p>Note that the convenience routines are described under get_args(3f): dget(3f), iget(3f), lget(3f), rget(3f), sget(3f), cget(3f) dgets(3f), igets(3f), lgets(3f), rgets(3f), sgets(3f), cgets(3f)</p>
