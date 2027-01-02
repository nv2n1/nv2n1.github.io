---
title: "set_args(3)"
name: "set_args"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_args/"
description: "set_args(3f) – [ARGUMENTS:M_CLI2] command line argument parsing (LICENSE:PD)"
---

<p>set_args(3f) – [ARGUMENTS:M_CLI2] command line argument parsing (LICENSE:PD)</p>
 <h2>SYNOPSIS</h2>
<pre><code>subroutine set_args(prototype,help_text,version_text,ierr,errmsg)
     character(len=*),intent(in),optional              :: prototype
     character(len=*),intent(in),optional              :: help_text(:)
     character(len=*),intent(in),optional              :: version_text(:)
     integer,intent(out),optional                      :: ierr
     character(len=:),intent(out),allocatable,optional :: errmsg</code></pre><h2>DESCRIPTION</h2>
<p>SET_ARGS(3f) requires a unix-like command prototype which defines the command-line options and their default values. When the program is executed this and the command-line options are applied and the resulting values are placed in an internal table for retrieval via GET_ARGS(3f).</p>
<p>The built-in <b>--help</b> and <b>--version</b> options require optional help_text and version_text values to be provided to be particularly useful.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>PROTOTYPE</b></dt> 
<dd>composed of all command arguments concatenated into a Unix-like command prototype string. For example:</dd>
</dl>

<pre>                call set_args('-L F --ints 1,2,3 --title &quot;my title&quot; -R 10.3')
</pre>
<p>The following options are predefined for all commands:</p> <p>see &quot;DEFINING THE PROTOTYPE&quot; in the next section for further details.</p> <dl> 
<dt><b>HELP_TEXT</b></dt> 
<dd>if present, will be displayed when the program is called with a <b>--help</b> switch, and then the program will terminate. If help text is not supplied the command line initialization string will be echoed.</dd> 
<dt><b>VERSION_TEXT</b></dt> 
<dd>if present, any version text defined will be displayed when the program is called with a <b>--version</b> switch, and then the program will terminate.</dd> 
<dt><b>IERR</b></dt> 
<dd>if present a non-zero option is returned when an error occurs instead of the program terminating.</dd> 
<dt><b>ERRMSG</b></dt> 
<dd>a description of the error if ierr is present.</dd>
</dl> <h2>DEFINING THE PROTOTYPE</h2>
<ul> <li>Keywords start with a single dash for short single-character keywords, and with two dashes for longer keywords.</li> <li>all keywords on the prototype MUST get a value.</li>
</ul> <ul> <li>logicals must be set to an unquoted F.</li> <li>strings must be delimited with double-quotes. Since internal double-quotes are represented with two double-quotes the string must be at least one space.</li>
</ul> <ul> <li>numeric keywords are not allowed; but this allows negative numbers to be used as values.</li> <li>lists of values should be comma-delimited unless a user-specified delimiter is used. The prototype must use the same array delimiters as the call to get the value.</li> <li>to define a zero-length allocatable array make the value a delimiter (usually a comma) or an empty set of braces (&quot;[]&quot;).</li>
</ul> <h3>LONG AND SHORT NAMES</h3>
<p>Long keywords start with two dashes followed by more than one letter. Short keywords are a dash followed by a single letter.</p>
<ul> <li>It is recommended long names (<b>--keyword</b>) should be all lowercase but are case-sensitive by default, unless &quot;set_mode('ignorecase')&quot; is in effect.</li> <li>Long names should always be more than one character.</li> <li>The recommended way to have short names is to suffix the long name with :LETTER in the definition.</li>
</ul> <p>If this syntax is used then logical shorts may be combined on the command line when &quot;set_mode('strict')&quot; is in effect.</p> <h3>SPECIAL BEHAVIORS</h3>
<ul> <li>A special behavior occurs if a keyword name ends in ::. When the program is called the next parameter is taken as a value even if it starts with -. This is not generally recommended but is useful in rare cases where non-numeric values starting with a dash are desired.</li> <li>If the prototype ends with &quot;--&quot; a special mode is turned on where anything after &quot;--&quot; on input goes into the variable REMAINING with values double-quoted and also into the array ARGS instead of becoming elements in the UNNAMED array. This is not needed for normal processing, but was needed for a program that needed this behavior for its subcommands.</li>
</ul> <p>That is, for a normal call all unnamed values go into UNNAMED and ARGS and REMAINING are ignored. So for</p>

<pre>         call set_args('-x 10 -y 20 ')
</pre><p>A program invocation such as</p>
<pre>         xx a b c -- A B C &quot; dd &quot;
</pre><p>results in</p>
<pre>      UNNAMED= ['a','b','c','A','B','C',' dd']
      REMAINING= ''
      ARGS= [character(len=0) :: ] ! ie, an empty character array
</pre><p>Whereas</p>
<pre>      call set_args('-x 10 -y 20 --')
</pre><p>generates the following output from the same program execution:</p>
<pre>      UNNAMED= ['a','b','c']
      REMAINING= '&quot;A&quot; &quot;B&quot; &quot;C&quot; &quot; dd &quot;'
      ARGS= ['A','B','C,' dd']
</pre> <h2>USAGE NOTES</h2>
<p>When invoking the program line note the (subject to change) following restrictions (which often differ between various command-line parsers):</p>
<ul> <li>values for duplicate keywords are appended together with a space separator when a command line is executed by default.</li> <li>shuffling is not supported. Values immediately follow their keywords.</li> <li>Only short Boolean keywords can be bundled together. If allowing bundling is desired call &quot;set_mode('strict')&quot;. This will require prefixing long names with &quot;--&quot; and short names with &quot;-&quot;. Otherwise M_CLI2 relaxes that requirement and mostly does not care what prefix is used for a keyword. But this would make it unclear what was meant by &quot;<b>-ox</b>&quot; if allowed options were &quot;<b>-o</b> F <b>-x</b> F <b>--ox</b> F &quot; for example, so &quot;strict&quot; mode is required to remove the ambiguity.</li> <li>if a parameter value of just &quot;-&quot; is supplied it is converted to the string &quot;stdin&quot;.</li> <li>values not needed for a keyword value go into the character array &quot;UNNAMED&quot;.</li>
</ul> <p>In addition if the keyword &quot;--&quot; is encountered on the command line the rest of the command line goes into the character array &quot;UNNAMED&quot;.</p> <h2>EXAMPLE</h2>
<p>Sample program:</p>

<pre>    program demo_set_args
    use M_CLI2,  only : filenames=&gt;unnamed, set_args, get_args
    use M_CLI2,  only : get_args_fixed_size
    implicit none
    integer                      :: i
    ! DEFINE ARGS
    real                         :: x, y, z
    real                         :: p(3)
    character(len=:),allocatable :: title
    logical                      :: l, lbig
    integer,allocatable          :: ints(:)
    !
    !  DEFINE COMMAND (TO SET INITIAL VALUES AND ALLOWED KEYWORDS)
    !  AND READ COMMAND LINE
    call set_args(' &amp;
       ! reals
       &amp; -x 1 -y 2.3 -z 3.4e2 &amp;
       ! integer array
       &amp; -p -1,-2,-3 &amp;
       ! always double-quote strings
       &amp; --title &quot;my title&quot; &amp;
       ! string should be a single character at a minimum
       &amp; --label &quot; &quot;, &amp;
       ! set all logical values to F
       &amp; -l F -L F &amp;
       ! set allocatable size to zero if you like by using a delimiter
       &amp; --ints , &amp;
       &amp; ')
    ! ASSIGN VALUES TO ELEMENTS
    !     SCALARS
    call get_args('x',x)
    call get_args('y',y)
    call get_args('z',z)
    call get_args('l',l)
    call get_args('L',lbig)
    call get_args('ints',ints)      ! ALLOCATABLE ARRAY
    call get_args('title',title)    ! ALLOCATABLE STRING
    call get_args_fixed_size('p',p) ! NON-ALLOCATABLE ARRAY
    ! USE VALUES
    write(*,*)'x=',x
    write(*,*)'y=',y
    write(*,*)'z=',z
    write(*,*)'p=',p
    write(*,*)'title=',title
    write(*,*)'ints=',ints
    write(*,*)'l=',l
    write(*,*)'L=',lbig
    ! UNNAMED VALUES
    if(size(filenames) &gt; 0)then
       write(*,'(i6.6,3a)')(i,'[',filenames(i),']',i=1,size(filenames))
    endif
    end program demo_set_args
</pre> <h2>RESPONSE FILES</h2>
<p>If you have no interest in using external files as abbreviations you can ignore this section. Otherwise, before calling set_args(3f) add:</p>

<pre>    use M_CLI2, only : set_mode
    call set_mode('response_file')
</pre><p>M_CLI2 Response files are small files containing CLI (Command Line Interface) arguments that end with &quot;.rsp&quot; that can be used when command lines are so long that they would exceed line length limits or so complex that it is useful to have a platform-independent method of creating an abbreviation.</p><p>Shell aliases and scripts are often used for similar purposes (and allow for much more complex conditional execution, of course), but they generally cannot be used to overcome line length limits and are typically platform-specific.</p>
<p>Examples of commands that support similar response files are the Clang and Intel compilers, although there is no standard format for the files.</p>
<p>They are read if you add options of the syntax &quot;@NAME&quot; as the FIRST parameters on your program command line calls. They are not recursive -- that is, an option in a response file cannot be given the value &quot;@NAME2&quot; to call another response file.</p>
<p>More than one response name may appear on a command line.</p>
<p>They are case-sensitive names.</p>
<p>Note &quot;@&quot; s a special character in Powershell, and requires being escaped with a grave character.</p> <h3>LOCATING RESPONSE FILES</h3>
<p>A search for the response file always starts with the current directory. The search then proceeds to look in any additional directories specified with the colon-delimited environment variable CLI_RESPONSE_PATH.</p>
<p>The first resource file found that results in lines being processed will be used and processing stops after that first match is found. If no match is found an error occurs and the program is stopped.</p> <h3>RESPONSE FILE SECTIONS</h3>
<p>A simple response file just has options for calling the program in it prefixed with the word &quot;options&quot;. But they can also contain section headers to denote selections that are only executed when a specific OS is being used, print messages, and execute system commands.</p> <h3>SEARCHING FOR OSTYPE IN REGULAR FILES</h3>
<p>So assuming the name @NAME was specified on the command line a file named NAME.rsp will be searched for in all the search directories and then in that file a string that starts with the string @OSTYPE (if the environment variables $OS and $OSTYPE are not blank. $OSTYPE takes precedence over $OS).</p> <h3>SEARCHING FOR UNLABELED DIRECTIVES IN REGULAR FILES</h3>
<p>Then, the same files will be searched for lines above any line starting with &quot;@&quot;. That is, if there is no special section for the current OS it just looks at the top of the file for unlabeled options.</p> <h3>SEARCHING FOR OSTYPE AND NAME IN THE COMPOUND FILE</h3>
<p>In addition or instead of files with the same name as the @NAME option on the command line, you can have one file named after the executable name that contains multiple abbreviation names.</p>
<p>So if your program executable is named EXEC you create a single file called EXEC.rsp and can append all the simple files described above separating them with lines of the form @OSTYPE@NAME or just @NAME.</p>
<p>So if no specific file for the abbreviation is found a file called &quot;EXEC.rsp&quot; is searched for where &quot;EXEC&quot; is the name of the executable. This file is always a &quot;compound&quot; response file that uses the following format:</p>
<p>Any compound EXEC.rsp file found in the current or searched directories will be searched for the string @OSTYPE@NAME first.</p>
<p>Then if nothing is found, the less specific line @NAME is searched for.</p> <h3>THE SEARCH IS OVER</h3>
<p>Sounds complicated but actually works quite intuitively. Make a file in the current directory and put options in it and it will be used. If that file ends up needing different cases for different platforms add a line like &quot;@Linux&quot; to the file and some more lines and that will only be executed if the environment variable OSTYPE or OS is &quot;Linux&quot;. If no match is found for named sections the lines at the top before any &quot;@&quot; lines will be used as a default if no match is found.</p>
<p>If you end up using a lot of files like this you can combine them all together and put them into a file called &quot;program_name&quot;.rsp and just put lines like @NAME or @OSTYPE@NAME at that top of each selection.</p>
<p>Now, back to the details on just what you can put in the files.</p> <h2>SPECIFICATION FOR RESPONSE FILES</h2> <h3>SIMPLE RESPONSE FILES</h3>
<p>The first word of a line is special and has the following meanings:</p>

<pre>   options|-  Command options following the rules of the SET_ARGS(3f)
              prototype. So
               o It is preferred to specify a value for all options.
               o double-quote strings.
               o give a blank string value as &quot; &quot;.
               o use F|T for lists of logicals,
               o lists of numbers should be comma-delimited.
               o --usage, --help, --version, --verbose, and unknown
                 options are ignored.
   comment|#  Line is a comment line
   system|!   System command.
              System commands are executed as a simple call to
              system (so a cd(1) or setting a shell variable
              would not effect subsequent lines, for example)
              BEFORE the command being processed.
   print|&gt;    Message to screen
   stop       display message and stop program.
</pre><p>NOTE: system commands are executed when encountered, but options are gathered from multiple option lines and passed together at the end of processing of the block; so all commands will be executed BEFORE the command for which options are being supplied no matter where they occur.</p><p>So if a program that does nothing but echos its parameters</p>

<pre>   program testit
   use M_CLI2, only : set_args, rget, sget, lget, set_mode
   implicit none
      real :: x,y                           ; namelist/args/ x,y
      character(len=:),allocatable :: title ; namelist/args/ title
      logical :: big                        ; namelist/args/ big
      call set_mode('response_file')
      call set_args('-x 10.0 -y 20.0 --title &quot;my title&quot; --big F')
      x=rget('x')
      y=rget('y')
      title=sget('title')
      big=lget('big')
      write(*,nml=args)
   end program testit
</pre><p>And a file in the current directory called &quot;a.rsp&quot; contains</p>
<pre>    # defaults for project A
    options -x 1000 -y 9999
    options --title &quot; &quot;
    options --big T
</pre><p>The program could be called with</p>
<pre>    $myprog     # normal call
     X=10.0 Y=20.0 TITLE=&quot;my title&quot;
    $myprog @a  # change defaults as specified in &quot;a.rsp&quot;
    X=1000.0 Y=9999.0 TITLE=&quot; &quot;
    # change defaults but use any option as normal to override defaults
    $myprog @a -y 1234
     X=1000.0 Y=1234.0 TITLE=&quot; &quot;
</pre> <h3>COMPOUND RESPONSE FILES</h3>
<p>A compound response file has the same basename as the executable with a &quot;.rsp&quot; suffix added. So if your program is named &quot;myprg&quot; the filename must be &quot;myprg.rsp&quot;.</p>

<pre>   Note that here `basename` means the last leaf of the
   name of the program as returned by the Fortran intrinsic
   GET_COMMAND_ARGUMENT(0,...) trimmed of anything after a period (&quot;.&quot;),
   so it is a good idea not to use hidden files.
</pre><p>Unlike simple response files compound response files can contain multiple setting names.</p><p>Specifically in a compound file if the environment variable $OSTYPE (first) or $OS is set the first search will be for a line of the form (no leading spaces should be used):</p>

<pre>   @OSTYPE@alias_name
</pre><p>If no match or if the environment variables $OSTYPE and $OS were not set or a match is not found then a line of the form</p>
<pre>   @alias_name
</pre><p>is searched for in simple or compound files. If found subsequent lines will be ignored that start with &quot;@&quot; until a line not starting with &quot;@&quot; is encountered. Lines will then be processed until another line starting with &quot;@&quot; is found or end-of-file is encountered.</p><h3>COMPOUND RESPONSE FILE EXAMPLE</h3>
<p>An example compound file</p>

<pre>   #################
   @if
   &gt; RUNNING TESTS USING RELEASE VERSION AND ifort
   options test --release --compiler ifort
   #################
   @gf
   &gt; RUNNING TESTS USING RELEASE VERSION AND gfortran
   options test --release --compiler gfortran
   #################
   @nv
   &gt; RUNNING TESTS USING RELEASE VERSION AND nvfortran
   options test --release --compiler nvfortran
   #################
   @nag
   &gt; RUNNING TESTS USING RELEASE VERSION AND nagfor
   options test --release --compiler nagfor
   #
   #################
   # OS-specific example:
   @Linux@install
   #
   # install executables in directory (assuming install(1) exists)
   #
   system mkdir -p ~/.local/bin
   options run --release T --runner &quot;install -vbp -m 0711 -t ~/.local/bin&quot;
   @install
   STOP INSTALL NOT SUPPORTED ON THIS PLATFORM OR $OSTYPE NOT SET
   #
   #################
   @fpm@testall
   #
   !fpm test --compiler nvfortran
   !fpm test --compiler ifort
   !fpm test --compiler gfortran
   !fpm test --compiler nagfor
   STOP tests complete. Any additional parameters were ignored
   #################
</pre><p>Would be used like</p>
<pre>   fpm @install
   fpm @nag --
   fpm @testall
</pre> <h3>NOTES</h3>
<p>The intel Fortran compiler now calls the response files &quot;indirect files&quot; and does not add the implied suffix &quot;.rsp&quot; to the files anymore. It also allows the @NAME syntax anywhere on the command line, not just at the beginning. -- 20201212</p> <h2>AUTHOR</h2>
<p>John S. Urban, 2019</p> <h2>LICENSE</h2>
<p>Public Domain</p>
