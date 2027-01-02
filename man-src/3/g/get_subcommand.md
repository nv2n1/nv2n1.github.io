---
title: "get_subcommand(3)"
name: "get_subcommand"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_subcommand/"
description: "get_subcommand(3f) – [ARGUMENTS:M_CLI2] special-case routine for handling subcommands on a command line (LICENSE:PD)"
---

<p>get_subcommand(3f) – [ARGUMENTS:M_CLI2] special-case routine for handling subcommands on a command line (LICENSE:PD)</p>
 <h2>SYNOPSIS</h2>
<pre><code>function get_subcommand()
    character(len=:),allocatable :: get_subcommand</code></pre><h2>DESCRIPTION</h2>
<p>In the special case when creating a program with subcommands it is assumed the first word on the command line is the subcommand. A routine is required to handle response file processing, therefore this routine (optionally processing response files) returns that first word as the subcommand name.</p>
<p>It should not be used by programs not building a more elaborate command with subcommands.</p> <h2>RETURNS</h2>
<dl> 
<dt><b>NAME</b></dt> 
<dd>name of subcommand</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample program:</p>

<pre>   program demo_get_subcommand
   !x! SUBCOMMANDS
   !x! For a command with subcommands like git(1)
   !x! you can make separate namelists for each subcommand.
   !x! You can call this program which has two subcommands (run, test),
   !x! like this:
   !x!    demo_get_subcommand --help
   !x!    demo_get_subcommand run -x -y -z --title -l -L
   !x!    demo_get_subcommand test --title -l -L --testname
   !x!    demo_get_subcommand run --help
      implicit none
   !x! DEFINE VALUES TO USE AS ARGUMENTS WITH INITIAL VALUES
      real               :: x=-999.0,y=-999.0,z=-999.0
      character(len=80)  :: title=&quot;not set&quot;
      logical            :: l=.false.
      logical            :: l_=.false.
      character(len=80)  :: testname=&quot;not set&quot;
      character(len=20)  :: name
      call parse(name) !x! DEFINE AND PARSE COMMAND LINE
      !x! ALL DONE CRACKING THE COMMAND LINE.
      !x! USE THE VALUES IN YOUR PROGRAM.
      write(*,*)'command was ',name
      write(*,*)'x,y,z .... ',x,y,z
      write(*,*)'title .... ',title
      write(*,*)'l,l_ ..... ',l,l_
      write(*,*)'testname . ',testname
   contains
   subroutine parse(name)
   !x! PUT EVERYTHING TO DO WITH COMMAND PARSING HERE FOR CLARITY
   use M_CLI2, only : set_args, get_args, get_args_fixed_length
   use M_CLI2, only : get_subcommand, set_mode
   character(len=*)              :: name    ! the subcommand name
   character(len=:),allocatable  :: help_text(:), version_text(:)
      call set_mode('response_file')
   ! define version text
      version_text=[character(len=80) :: &amp;
         '@(#)PROGRAM:     demo_get_subcommand            &gt;', &amp;
         '@(#)DESCRIPTION: My demo program  &gt;', &amp;
         '@(#)VERSION:     1.0 20200715     &gt;', &amp;
         '@(#)AUTHOR:      me, myself, and I&gt;', &amp;
         '@(#)LICENSE:     Public Domain    &gt;', &amp;
         '' ]
       ! general help for &quot;demo_get_subcommand --help&quot;
       help_text=[character(len=80) :: &amp;
        ' allowed subcommands are          ', &amp;
        '   * run  -l -L --title -x -y -z  ', &amp;
        '   * test -l -L --title           ', &amp;
        '' ]
      ! find the subcommand name by looking for first word on command
      ! not starting with dash
      name = get_subcommand()
      select case(name)
      case('run')
       help_text=[character(len=80) :: &amp;
        '                                  ', &amp;
        ' Help for subcommand &quot;run&quot;        ', &amp;
        '                                  ', &amp;
        '' ]
       call set_args( &amp;
       &amp; '-x 1 -y 2 -z 3 --title &quot;my title&quot; -l F -L F',&amp;
       &amp; help_text,version_text)
       call get_args('x',x)
       call get_args('y',y)
       call get_args('z',z)
       call get_args_fixed_length('title',title)
       call get_args('l',l)
       call get_args('L',l_)
      case('test')
       help_text=[character(len=80) :: &amp;
        '                                  ', &amp;
        ' Help for subcommand &quot;test&quot;       ', &amp;
        '                                  ', &amp;
        '' ]
       call set_args(&amp;
       &amp; '--title &quot;my title&quot; -l F -L F --testname &quot;Test&quot;',&amp;
       &amp; help_text,version_text)
       call get_args_fixed_length('title',title)
       call get_args('l',l)
       call get_args('L',l_)
       call get_args_fixed_length('testname',testname)
      case default
       ! process help and version
       call set_args(' ',help_text,version_text)
       write(*,'(*(a))')'unknown or missing subcommand [',trim(name),']'
       write(*,'(a)')[character(len=80) ::  &amp;
       ' allowed subcommands are          ', &amp;
       '   * run  -l -L -title -x -y -z   ', &amp;
       '   * test -l -L -title            ', &amp;
       '' ]
       stop
      end select
   end subroutine parse
   end program demo_get_subcommand
</pre> <h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p>
