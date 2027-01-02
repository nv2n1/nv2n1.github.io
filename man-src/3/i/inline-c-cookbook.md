---
title: "Inline::C::Cookbook(3)"
name: "inline-c-cookbook"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-c-cookbook/"
description: "Inline::C::Cookbook – A Cornucopia of Inline C Recipes"
---

<p>Inline::C::Cookbook – A Cornucopia of Inline C Recipes</p> <h2>DESCRIPTION</h2>
<p>It's a lot easier for most of us to cook a meal from a recipe, rather than just throwing things into a pot until something edible forms. So it is with programming as well. &quot;Inline.pm&quot; makes C programming for Perl as easy as possible. Having a set of easy to understand samples, makes it simpler yet.</p>
<p>This Cookbook is intended to be an evergrowing repository of small yet complete coding examples; each showing how to accomplish a particular task with Inline. Each example is followed by a short discussion, explaining in detail the particular features that are being demonstrated.</p>
<p>Many of these recipes are adapted from email discussions I have had with Inline users around the world. It has been my experience so far, that Inline provides an elegant solution to almost all problems involving Perl and C.</p>
<p>Bon Appetit!</p> <h2>APPETIZERS</h2> <h3>Hello, world</h3>
<dl> 
<dt>Problem</dt> 

</dl>
<p>It seems that the first thing any programmer wants to do when he learns a new programming technique is to use it to greet the Earth. How can I do this using Inline?</p>
<dl> 
<dt>Solution</dt> 
<dd> <pre>    use Inline C =&gt; &lt;&lt;'...';
    void greet() {
      printf(&quot;Hello, world\n&quot;);
    }
    ...
    greet;
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>Nothing too fancy here. We define a single C function greet() which prints a message to STDOUT. One thing to note is that since the Inline code comes before the function call to &quot;greet&quot;, we can call it as a bareword (no parentheses).</dd> 
<dt>See Also</dt> 
<dd>See Inline and Inline::C for basic info about &quot;Inline.pm&quot;.</dd> 
<dt>Credits</dt> 

</dl> <ul> <li>Brian Kernigan</li> <li>Dennis Ritchie</li>
</ul>  <h3>One Liner</h3>
<dl> 
<dt>Problem</dt> 
<dd>A concept is valid in Perl only if it can be shown to work in one line. Can Inline reduce the complexities of Perl/C interaction to a one-liner?</dd> 
<dt>Solution</dt> 
<dd> <pre>    perl -e 'use Inline C=&gt;q{void greet(){printf(&quot;Hello, world\n&quot;);}};greet'
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>Try doing that in XS :-)</dd> 
<dt>See Also</dt> 
<dd>My email signature of late is:  <pre>    perl -le 'use Inline C=&gt;q{SV*JAxH(char*x){return newSVpvf(&quot;Just Another %s Hacker&quot;,x);}};print JAxH+Perl'
    </pre> <p>A bit fancier but a few bytes too long to qualify as a true one liner :-(</p> </dd> 
<dt>Credits</dt> 
<dd>&quot;Eli the Bearded&quot; &lt;elijah@workspot.net&gt; gave me the idea that I should have an Inline one-liner as a signature.</dd>
</dl> <h2>MEAT &amp; POTATOES</h2> <h3>Data Types</h3>
<dl> 
<dt>Problem</dt> 
<dd>How do I pass different types of data to and from Inline C functions; like strings, numbers and integers?</dd> 
<dt>Solution</dt> 
<dd> <pre>    # vowels.pl
    use Inline 'C';
    $filename = $ARGV[0];
    die &quot;Usage: perl vowels.pl filename\n&quot; unless -f $filename;
    $text = join '', &lt;&gt;;           # slurp input file
    $vp = vowel_scan($text);       # call our function
    $vp = sprintf(&quot;%03.1f&quot;, $vp * 100);  # format for printing
    print &quot;The letters in $filename are $vp% vowels.\n&quot;;
    __END__
    __C__
    /* Find percentage of vowels to letters */
    double vowel_scan(char* str) {
      int letters = 0;
      int vowels = 0;
      int i = 0;
      char c;
      char normalize = 'a' ^ 'A';
      /* normalize forces lower case in ASCII; upper in EBCDIC */
      char A = normalize | 'a';
      char E = normalize | 'e';
      char I = normalize | 'i';
      char O = normalize | 'o';
      char U = normalize | 'u';
      char Z = normalize | 'z';
      while(c = str[i++]) {
        c |= normalize;
        if (c &gt;= A &amp;&amp; c &lt;= Z) {
           letters++;
           if (c == A || c == E || c == I || c == O || c == U)
             vowels++;
        }
      }
      return letters ? ((double) vowels / letters) : 0.0;
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This script takes a file name from the command line and prints the ratio of vowels to letters in that file. &quot;vowels.pl&quot; uses an Inline C function called &quot;vowel_scan&quot;, that takes a string argument, and returns the percentage of vowels as a floating point number between 0 and 1. It handles upper and lower case letters, and works with ASCII and EBCDIC. It is also quite fast. <p>Running this script produces:</p>  <pre>    &gt; perl vowels.pl /usr/share/dict/words
    The letters in /usr/share/dict/words are 37.5% vowels.
    </pre> <p>It is very important to note that the examples in this cookbook use &quot;char *&quot; to mean a string. Internally Perl has various mechanisms to deal with strings that contain characters with code points above 255, using Unicode. This means that naively treating strings as &quot;char *&quot;, an array of 8-bit characters, can lead to problems. You need to be aware of this and consider using a UTF-8 library to deal with strings.</p> </dd> 
<dt>See Also</dt> 
<dd>The Perl Journal vol #19 has an article about Inline which uses this example.</dd> 
<dt>Credits</dt> 
<dd>This example was reprinted by permission of The Perl Journal. It was edited to work with Inline v0.30 and higher.</dd>
</dl> <h3>Variable Argument Lists</h3>
<dl> 
<dt>Problem</dt> 

</dl>
<p>How do I pass a variable-sized list of arguments to an Inline C function?</p>
<dl> 
<dt>Solution</dt> 
<dd> <pre>    greet(qw(Sarathy Jan Sparky Murray Mike));
    use Inline C =&gt; &lt;&lt;'END_OF_C_CODE';
    void greet(SV* name1, ...) {
      Inline_Stack_Vars;
      int i;
      for (i = 0; i &lt; Inline_Stack_Items; i++)
        printf(&quot;Hello %s!\n&quot;, SvPV(Inline_Stack_Item(i), PL_na));
      Inline_Stack_Void;
    }
    END_OF_C_CODE
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This little program greets a group of people, such as my coworkers. We use the &quot;C&quot; ellipsis syntax: &quot;&quot;...&quot;&quot;, since the list can be of any size. <p>Since there are no types or names associated with each argument, we can't expect XS to handle the conversions for us. We'll need to pop them off the <b>Stack</b> ourselves. Luckily there are two functions (macros) that make this a very easy task.</p> <p>First, we need to begin our function with a &quot;&quot;Inline_Stack_Vars&quot;&quot; statement. This defines a few internal variables that we need to access the <b>Stack</b>. Now we can use &quot;&quot;Inline_Stack_Items&quot;&quot;, which returns an integer containing the number of arguments passed to us from Perl.</p> <p><b>NOTE:</b> It is important to <i>only</i> use &quot;&quot;Inline_Stack_&quot;&quot; macros when there is an ellipsis (&quot;...&quot;) in the argument list, <i>or</i> the function has a return type of void.</p> <p>Second, we use the Inline_Stack_Item(x) function to access each argument where &quot;0 &lt;= x &lt; items&quot;.</p> <p><b>NOTE:</b> When using a variable length argument list, you have to specify at least one argument before the ellipsis. (On my compiler, anyway.) When XS does it's argument checking, it will complain if you pass in less than the number of <i>defined</i> arguments. Therefore, there is currently no way to pass an empty list when a variable length list is expected.</p> </dd> 
<dt>See Also</dt> 
 
<dt>Credits</dt> 

</dl> <h3>Multiple Return Values</h3>
<dl> 
<dt>Problem</dt> 
<dd>How do I return a list of values from a C function?</dd> 
<dt>Solution</dt> 
<dd> <pre>    print map {&quot;$_\n&quot;} get_localtime(time);
    use Inline C =&gt; &lt;&lt;'END_OF_C_CODE';
    #include &lt;time.h&gt;
    void get_localtime(SV * utc) {
      const time_t utc_ = (time_t)SvIV(utc);
      struct tm *ltime = localtime(&amp;utc_);
      Inline_Stack_Vars;
      Inline_Stack_Reset;
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_year)));
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_mon)));
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_mday)));
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_hour)));
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_min)));
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_sec)));
      Inline_Stack_Push(sv_2mortal(newSViv(ltime-&gt;tm_isdst)));
      Inline_Stack_Done;
    }
    END_OF_C_CODE
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>Perl is a language where it is common to return a list of values from a subroutine call instead of just a single value. C is not such a language. In order to accomplish this in C we need to manipulate the Perl call stack by hand. Luckily, Inline provides macros to make this easy. <p>This example calls the system &quot;localtime&quot;, and returns each of the parts of the time struct; much like the perl builtin localtime(). On each stack push, we are creating a new Perl integer (SVIV) and mortalizing it. The <b>sv_2mortal()</b> call makes sure that the reference count is set properly. Without it, the program would leak memory.</p> <p>NOTE: The &quot;#include&quot; statement is not really needed, because Inline <br/> automatically includes the Perl headers which include almost all <br/> standard system calls.</p> </dd> 
<dt>See Also</dt> 
<dd>For more information on the Inline stack macros, see Inline::C.</dd> 
<dt>Credits</dt> 
<dd>Richard Anderson &lt;starfire@zipcon.net&gt; contributed the original idea for this snippet.</dd>
</dl> <h3>Multiple Return Values (Another Way)</h3>
<dl> 
<dt>Problem</dt> 
<dd>How can I pass back more than one value without using the Perl Stack?</dd> 
<dt>Solution</dt> 
<dd> <pre>    use Inline::Files;
    use Inline 'C';
    my ($foo, $bar);
    change($foo, $bar);
    print &quot;\$foo = $foo\n&quot;;
    print &quot;\$bar = $bar\n&quot;;
    __C__
    int change(SV* var1, SV* var2) {
      sv_setpvn(var1, &quot;Perl Rocks!&quot;, 11);
      sv_setpvn(var2, &quot;Inline Rules!&quot;, 13);
      return 1;
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>Most perl function interfaces return values as a list of one or more scalars. Very few like &quot;chomp&quot;, will modify an input scalar in place. On the other hand, in C you do this quite often. Values are passed in by reference and modified in place by the called function. <p>It turns out that we can do that with Inline as well. The secret is to use a type of '&quot;SV*&quot;' for each argument that is to be modified. This ensures passing by reference, because no typemapping is needed.</p> <p>The function can then use the Perl5 API to operate on that argument. When control returns to Perl, the argument will retain the value set by the C function. In this example we passed in 2 empty scalars and assigned values directly to them.</p> </dd> 
<dt>See Also</dt> 
 
<dt>Credits</dt> 
<dd>Ned Konz &lt;ned@bike-nomad.com&gt; brought this behavior to my attention. He also pointed out that he is not the world famous computer cyclist Steve Roberts ( &lt;http://www.microship.com&gt; ), but he is close ( &lt;http://bike-nomad.com&gt; ). Thanks Ned.</dd>
</dl> <h3>Taking an array-ref as an argument</h3>
<dl> 
<dt>Problem</dt> 
<dd>How can I take a Perl array-ref as an argument in my C function?</dd> 
<dt>Solution</dt> 
<dd> <pre>    SV *sum(SV *array) {
        int total = 0;
        int numelts, i;
        if ((!SvROK(array))
            || (SvTYPE(SvRV(array)) != SVt_PVAV)
            || ((numelts = av_len((AV *)SvRV(array))) &lt; 0)
        ) {
            return &amp;PL_sv_undef;
        }
        for (i = 0; i &lt;= numelts; i++) {
            total += SvIV(*av_fetch((AV *)SvRV(array), i, 0));
        }
        return newSViv(total);
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This example returns &quot;undef&quot; if given a non-ref, or a non-array-ref, or a ref to an empty array. You can see how you might expand this to take more than one array-ref.</dd>
</dl> <h3>Using Memory</h3>
<dl> 
<dt>Problem</dt> 
<dd>How should I allocate buffers in my Inline C code?</dd> 
<dt>Solution</dt> 
<dd> <pre>    print greeting('Ingy');
    use Inline C =&gt; &lt;&lt;'END_OF_C_CODE';
    SV* greeting(SV* sv_name) {
      return (newSVpvf(&quot;Hello %s!\n&quot;, SvPV(sv_name, PL_na)));
    }
    END_OF_C_CODE
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>In this example we will return the greeting to the caller, rather than printing it. This would seem mighty easy, except for the fact that we need to allocate a small buffer to create the greeting. <p>I would urge you to stay away from &quot;malloc&quot;ing your own buffer. Just use Perl's built in memory management. In other words, just create a new Perl string scalar. The function &quot;newSVpv&quot; does just that. And &quot;newSVpvf&quot; includes &quot;sprintf&quot; functionality.</p> <p>The other problem is getting rid of this new scalar. How will the ref count get decremented after we pass the scalar back? Perl also provides a function called &quot;sv_2mortal&quot;. Mortal variables die when the context goes out of scope. In other words, Perl will wait until the new scalar gets passed back and then decrement the ref count for you, thereby making it eligible for garbage collection. See &quot;perldoc perlguts&quot;.</p> <p>In this example the &quot;sv_2mortal&quot; call gets done under the hood by XS, because we declared the return type to be &quot;SV*&quot;.</p> <p>To view the generated XS code, run the command &quot;&quot;perl -MInline=INFO,FORCE,NOCLEAN example004.pl&quot;&quot;. This will leave the build directory intact and tell you where to find it.</p> </dd> 
<dt>See Also</dt> 
 
<dt>Credits</dt> 

</dl> <h3>Direct Access to Perl variables</h3>
<dl> 
<dt>Problem</dt> 
<dd>Can I write an Inline C function that can access a Perl variable directly without having to pass it as an argument?</dd> 
<dt>Solution</dt> 
<dd> <pre>    use strict;
    use warnings;
    use Inline C =&gt; &quot;DATA&quot;;
    our $mesh_data = &quot;MESH-POINTS 0.0 0.0 0.5 0.25 1.0 0.5 1.5 0.75&quot;;
    CalcSurfaceHeights();
    __DATA__
    __C__
    #define N_MP 4
    void CalcSurfaceHeights() {
       double x[N_MP], y[N_MP], z;
       int    ix;
       char   *mesh_data = SvPV_nolen(get_sv(&quot;main::mesh_data&quot;, 0));
       sscanf(mesh_data, &quot;MESH-POINTS %lf%lf%lf%lf%lf%lf%lf%lf&quot;,
                         x, y, x+1, y+1, x+2, y+2, x+3, y+3);
       for (ix=0; ix &lt; N_MP; ix++) {
          z = 0.5*( sin(x[ix]) + sin(y[ix]) );
          printf(&quot;Surface-Height: %6.3f Mesh-Point: %6.2f, %6.2f\n&quot;,
                 z, x[ix], y[ix]);
       }
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>There are really only two points that need an explanation to understand why the above code works. In the Perl section, you will notice the declaration  <pre>    our $mesh_data = &quot;...&quot;;
    </pre> <p>For Perl variables to be directly accessible from Inline::C functions, they must be declared as package variables. Lexical variables, those declared with <b>my</b>, cannot be accessed this way.</p> <p>In the C code section of the example, the following line is what makes direct access to the Perl variable work;</p>  <pre>    char *mesh_data = SvPV_nolen(get_sv(&quot;main::mesh_data&quot;, 0))
    </pre> <p>Here <b>SvPV_nolen()</b> returns a pointer to the C string contained in the scalar variable. The &quot;_nolen&quot; variation ignores the length of the C string. Hence, the function takes only a single argument, which is the SV* of the scalar variable.</p> <p>We could have used the usual two-argument form of <b>SvPV()</b> and, since we don't care about the string length, specified <b>PL_na</b> for the second argument. The function call would then change to,</p>  <pre>    SvPV(get_sv(&quot;main::mesh_data&quot;, 0), PL_na)
    </pre> <p>The function <b>get_sv()</b> returns the SV* of a named scalar package variable. It takes a C string, containing the fully qualified name of the variable, as the first argument. The second argument contains flag values related to data type. Since we are only reading the scalar variable, in our example, a value of 0 can be used.</p> </dd> 
<dt>See Also</dt> 

</dl> <ul> <li>perldoc perlguts</li> <li>perldoc perlapi</li>
</ul> 
<dl> 
<dt>Credits</dt> 
<dd>The code example and description were inspired by a discussion thread on the Inline mailing list (inline@perl.org).</dd>
</dl> <h2>FAST FOOD</h2> <h3>Inline CGI</h3>
<dl> 
<dt>Problem</dt> 
<dd>How do I use Inline securely in a CGI environment?</dd> 
<dt>Solution</dt> 
<dd> <pre>    #!/usr/bin/perl
    use CGI qw(:standard);
    use Inline Config =&gt;
      DIRECTORY =&gt; '/usr/local/apache/Inline';
    print
      header,
      start_html('Inline CGI Example'),
      h1(JAxH('Inline')),
      end_html;
    use Inline C =&gt; &lt;&lt;END;
    SV* JAxH(char* x) {
      return newSVpvf(&quot;Just Another %s Hacker&quot;, x);
    }
    END
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>The problem with running Inline code from a CGI script is that Inline <b>writes</b> to a build area on your disk whenever it compiles code. Most CGI scripts don't (and shouldn't) be able to create a directory and write into it. <p>The solution is to explicitly tell Inline which directory to use with the 'use Inline Config =&gt; DIRECTORY =&gt; ...' line. Then you need to give write access to that directory from the web server (CGI script).</p> <p>If you see this as a security hole, then there is another option. Give write access to yourself, but read-only access to the CGI script. Then run the script once by hand (from the command line). This will cause Inline to precompile the C code. That way the CGI will only need read access to the build directory (to load in the shared library from there).</p> <p>Just remember that whenever you change the C code, you need to precompile it again.</p> </dd> 
<dt>See Also</dt> 
<dd>See CGI for more information on using the &quot;CGI.pm&quot; module.</dd> 
<dt>Credits</dt> 

</dl> <h3>mod_perl</h3>
<dl> 
<dt>Problem</dt> 

</dl>
<p>How do I use Inline with mod_perl?</p>
<dl> 
<dt>Solution</dt> 
<dd> <pre>    package Factorial;
    use strict;
    use Inline Config =&gt;
               DIRECTORY =&gt; '/usr/local/apache/Inline',
               enable =&gt; 'UNTAINT';
    use Inline 'C';
    Inline-&gt;init;
    sub handler {
      my $r = shift;
      $r-&gt;send_http_header('text/plain');
      printf &quot;%3d! = %10d\n&quot;, $_, factorial($_) for 1..100;
      return Apache::Constants::OK;
    }
    1;
    __DATA__
    __C__
    double factorial(double x) {
      if (x &lt; 2) return 1;
      return x * factorial(x - 1)
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This is a fully functional mod_perl handler that prints out the factorial values for the numbers 1 to 100. Since we are using Inline under mod_perl, there are a few considerations to , um, consider. <p>First, mod_perl handlers are usually run with &quot;-T&quot; taint detection. Therefore, we need to enable the UNTAINT option. The next thing to deal with is the fact that this handler will most likely be loaded after Perl's compile time. Since we are using the DATA section, we need to use the special init() call. And of course we need to specify a DIRECTORY that mod_perl can compile into. <i>See the above CGI example for more info.</i></p> <p>Other than that, this is a pretty straightforward mod_perl handler, tuned for even more speed!</p> </dd> 
<dt>See Also</dt> 
<dd>See Stas Bekman's upcoming O'Reilly book on mod_perl to which this example was contributed.</dd>
</dl> <h3>Object Oriented Inline</h3>
<dl> 
<dt>Problem</dt> 

</dl>
<p>How do I implement Object Oriented programming in Perl using C objects?</p>
<dl> 
<dt>Solution</dt> 
<dd> <pre>    my $obj1 = Soldier-&gt;new('Benjamin', 'Private', 11111);
    my $obj2 = Soldier-&gt;new('Sanders', 'Colonel', 22222);
    my $obj3 = Soldier-&gt;new('Matt', 'Sergeant', 33333);
    for my $obj ($obj1, $obj2, $obj3) {
      print $obj-&gt;get_serial, &quot;) &quot;,
            $obj-&gt;get_name, &quot; is a &quot;,
            $obj-&gt;get_rank, &quot;\n&quot;;
    }
    #---------------------------------------------------------
    package Soldier;
    use Inline C =&gt; &lt;&lt;'END';
    /*
    Allocate memory with Newx if it's
    available - if it's an older perl
    that doesn't have Newx then we
    resort to using New.
    */
    #ifndef Newx
    #  define Newx(v,n,t) New(0,v,n,t)
    #endif
    typedef struct {
      char* name;
      char* rank;
      long  serial;
    } Soldier;
    SV* new(const char * classname, const char * name,
            const char * rank, long serial) {
      Soldier * soldier;
      SV      * obj;
      SV      * obj_ref;
      Newx(soldier, 1, Soldier);
      soldier-&gt;name = savepv(name);
      soldier-&gt;rank = savepv(rank);
      soldier-&gt;serial = serial;
      obj = newSViv((IV)soldier);
      obj_ref = newRV_noinc(obj);
      sv_bless(obj_ref, gv_stashpv(classname, GV_ADD));
      SvREADONLY_on(obj);
      return obj_ref;
    }
    char* get_name(SV* obj) {
      return ((Soldier*)SvIV(SvRV(obj)))-&gt;name;
    }
    char* get_rank(SV* obj) {
      return ((Soldier*)SvIV(SvRV(obj)))-&gt;rank;
    }
    long get_serial(SV* obj) {
      return ((Soldier*)SvIV(SvRV(obj)))-&gt;serial;
    }
    void DESTROY(SV* obj) {
      Soldier* soldier = (Soldier*)SvIV(SvRV(obj));
      Safefree(soldier-&gt;name);
      Safefree(soldier-&gt;rank);
      Safefree(soldier);
    }
    END
    </pre> </dd> 
<dt>Discussion</dt> 

</dl>
<p>Damian Conway has given us myriad ways of implementing OOP in Perl. This is one he might not have thought of.</p>
<p>The interesting thing about this example is that it uses Perl for all the OO bindings while using C for the attributes and methods.</p>
<p>If you examine the Perl code everything looks exactly like a regular OO example. There is a &quot;new&quot; method and several accessor methods. The familiar 'arrow syntax' is used to invoke them.</p>
<p>In the class definition (second part) the Perl &quot;package&quot; statement is used to name the object class or namespace. But that's where the similarities end Inline takes over.</p>
<p>The idea is that we call a C subroutine called new() which returns a blessed scalar. The scalar contains a readonly integer which is a C pointer to a Soldier struct. This is our object.</p>
<p>The new() function needs to malloc the memory for the struct and then copy the initial values into it using savepv(). This also allocates more memory (which we have to keep track of).</p>
<p>The accessor methods are pretty straightforward. They return the current value of their attribute.</p>
<p>The last method DESTROY() is called automatically by Perl whenever an object goes out of scope. This is where we can free all the memory used by the object.</p>
<p>That's it. It's a very simplistic example. It doesn't show off any advanced OO features, but it is pretty cool to see how easy the implementation can be. The important Perl call is newSVrv() which creates a blessed scalar.</p>
<dl> 
<dt>See Also</dt> 

</dl>
<p>Read &quot;Object Oriented Perl&quot; by Damian Conway, for more useful ways of doing OOP in Perl.</p>
<p>You can learn more Perl calls in perlapi. If you don't have Perl 5.6.0 or higher, visit &lt;http://www.perldoc.com/perl5.6/pod/perlapi.html&gt;</p> <h2>THE MAIN COURSE</h2> <h3>Exposing Shared Libraries</h3>
<dl> 
<dt>Problem</dt> 
<dd>You have this great C library and you want to be able to access parts of it with Perl.</dd> 
<dt>Solution</dt> 
<dd> <pre>    print get('http://www.axkit.org');
    use Inline C =&gt; Config =&gt;
               LIBS =&gt; '-lghttp';
    use Inline C =&gt; &lt;&lt;'END_OF_C_CODE';
    #include &lt;ghttp.h&gt;
    char *get(SV* uri) {
      SV* buffer;
      ghttp_request* request;
      buffer = NEWSV(0,0);
      request = ghttp_request_new();
      ghttp_set_uri(request, SvPV(uri, PL_na));
      ghttp_set_header(request, http_hdr_Connection, &quot;close&quot;);
      ghttp_prepare(request);
      ghttp_process(request);
      sv_catpv(buffer, ghttp_get_body(request));
      ghttp_request_destroy(request);
      return SvPV(buffer, PL_na);
    }
    END_OF_C_CODE
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This example fetches and prints the HTML from &lt;http://www.axkit.org&gt; Itrequires the GNOME http libraries. &lt;http://www.gnome.org&gt; <p>One of the most common questions I get is &quot;How can I use Inline to make use of some shared library?&quot;. Although it has always been possible to do so, the configuration was ugly, and there were no specific examples.</p> <p>With version 0.30 and higher, you can specify the use of shared libraries easily with something like this:</p>  <pre>    use Inline C =&gt; Config =&gt; LIBS =&gt; '-lghttp';
    use Inline C =&gt; &quot;code ...&quot;;
    </pre> <p>or</p>  <pre>    use Inline C =&gt; &quot;code ...&quot;, LIBS =&gt; '-lghttp';
    </pre> <p>To specify a specific library path, use:</p>  <pre>    use Inline C =&gt; &quot;code ...&quot;, LIBS =&gt; '-L/your/lib/path -lyourlib';
    </pre> <p>To specify an include path use:</p>  <pre>    use Inline C =&gt; &quot;code ...&quot;,
               LIBS =&gt; '-lghttp',
               INC =&gt; '-I/your/inc/path';
    </pre> </dd> 
<dt>See Also</dt> 
<dd>The &quot;LIBS&quot; and &quot;INC&quot; configuration options are formatted and passed into MakeMaker. For more info see ExtUtils::MakeMaker. For more options see Inline::C.</dd> 
<dt>Credits</dt> 
<dd>This code was written by Matt Sergeant &lt;matt@sergeant.org&gt;, author of many CPAN modules. The configuration syntax has been modified for use with Inline v0.30.</dd>
</dl> <h3>Automatic Function Wrappers</h3>
<dl> 
<dt>Problem</dt> 
<dd>You have some functions in a C library that you want to access from Perl exactly as you would from C.</dd> 
<dt>Solution</dt> 
<dd>The error function erf() is probably defined in your standard math library. Annoyingly, Perl does not let you access it. To print out a small table of its values, just say:  <pre>    perl -le 'use Inline C =&gt; q{ double erf(double); }, enable =&gt; &quot;autowrap&quot;; print &quot;$_ @{[erf($_)]}&quot; for (0..10)'
    </pre> <p>The excellent &quot;Term::ReadLine::Gnu&quot; implements Term::ReadLine using the GNU ReadLine library. Here is an easy way to access just readline() from that library:</p>  <pre>    package MyTerm;
    use Inline C =&gt; Config =&gt;
               enable =&gt; autowrap =&gt;
               LIBS =&gt; &quot;-lreadline -lncurses -lterminfo -ltermcap &quot;;
    use Inline C =&gt; q{ char * readline(char *); };
    package main;
    my $x = MyTerm::readline(&quot;xyz: &quot;);
    </pre> <p>Note however that it fails to free() the memory returned by readline, and that &quot;Term::ReadLine::Gnu&quot; offers a much richer interface.</p> </dd> 
<dt>Discussion</dt> 
<dd>We access existing functions by merely showing Inline their declarations, rather than a full definition. Of course the function declared must exist, either in a library already linked to Perl or in a library specified using the &quot;LIBS&quot; option. <p>The first example wraps a function from the standard math library, so Inline requires no additional &quot;LIBS&quot; directive. The second uses the Config option to specify the libraries that contain the actual compiled C code.</p> <p>This behavior is always disabled by default. You must enable the &quot;autowrap&quot; option to make it work.</p> </dd> 
<dt>See Also</dt> 

</dl> <ul> <li>&quot;readline&quot;</li> <li>&quot;Term::ReadLine::Gnu&quot;</li>
</ul> 
<dl> 
<dt>Credits</dt> 
<dd>GNU ReadLine was written by Brian Fox &lt;bfox@ai.mit.edu&gt; and Chet Ramey &lt;chet@ins.cwru.edu&gt;. Term::ReadLine::Gnu was written by Hiroo Hayashi &lt;hiroo.hayashi@computer.org&gt;. Both are far richer than the slim interface given here! <p>The idea of producing wrapper code given only a function declaration is taken from Swig by David M. Beazley &lt;beazley@cs.uchicago.edu&gt;.</p> <p>Ingy's inline editorial insight:</p> <p>This entire entry was contributed by Ariel Scolnicov &lt;ariels@compugen.co.il&gt;. Ariel also first suggested the idea for Inline to support function declaration processing.</p> </dd>
</dl> <h3>Replacing h2xs</h3>
<dl> 
<dt>Problem</dt> 
<dd>You have a complete C library that you want to access from Perl exactly as you would from C.</dd> 
<dt>Solution</dt> 
<dd>Just say:  <pre>    use IO::All;
    use Inline C =&gt; sub { io('allheaders.h')-&gt;all =~ s/LEPT_DLL extern//gr },
      enable =&gt; &quot;autowrap&quot;,
      libs =&gt; '-lleptonica';
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>In principle, you can use h2xs to wrap a C library into an XS module. One problem with this is that the C parser code is a little out of date. Also, since it works by generating a number of files, maintaining it when the C library changes is a certain amount of work. Using Inline to do the work is much easier. <p>If the header file needs some processing, like removing some text that a full C compiler can deal with, but the Inline::C parser cannot, as in the example above? Well, Perl is good at text-processing.</p> </dd>
</dl> <h3>Complex Data</h3>
<dl> 
<dt>Problem</dt> 

</dl>
<p>How do I deal with complex data types like hashes in Inline C?</p>
<dl> 
<dt>Solution</dt> 
<dd> <pre>    use Inline C =&gt; &lt;&lt;'END_OF_C_CODE';
    void dump_hash(SV* hash_ref) {
      HV* hash;
      HE* hash_entry;
      int num_keys, i;
      SV* sv_key;
      SV* sv_val;
      if (! SvROK(hash_ref))
        croak(&quot;hash_ref is not a reference&quot;);
      hash = (HV*)SvRV(hash_ref);
      num_keys = hv_iterinit(hash);
      for (i = 0; i &lt; num_keys; i++) {
        hash_entry = hv_iternext(hash);
        sv_key = hv_iterkeysv(hash_entry);
        sv_val = hv_iterval(hash, hash_entry);
        printf(&quot;%s =&gt; %s\n&quot;, SvPV(sv_key, PL_na), SvPV(sv_val, PL_na));
      }
      return;
    }
    END_OF_C_CODE
    my %hash = (
      Author =&gt; &quot;Ingy döt Net&quot;,
      Nickname =&gt; &quot;INGY&quot;,
      Module =&gt; &quot;Inline.pm&quot;,
      Version =&gt; &quot;0.30&quot;,
      Language =&gt; &quot;C&quot;,
    );
    dump_hash(\%hash);
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>The world is not made of scalars alone, although they are definitely the easiest creatures to deal with, when doing Inline stuff. Sometimes we need to deal with arrays, hashes, and code references, among other things. <p>Since Perl subroutine calls only pass scalars as arguments, we'll need to use the argument type &quot;SV*&quot; and pass references to more complex types.</p> <p>The above program dumps the key/value pairs of a hash. To figure it out, just curl up with perlapi for a couple hours. Actually, its fairly straight forward once you are familiar with the calls.</p> <p>Note the &quot;croak&quot; function call. This is the proper way to die from your C extensions.</p> </dd> 
<dt>See Also</dt> 
<dd>See perlapi for information about the Perl5 internal API.</dd> 
<dt>Credits</dt> 

</dl> <h3>Hash of Lists</h3>
<dl> 
<dt>Problem</dt> 

</dl>
<p>How do I create a Hash of Lists from C?</p>
<dl> 
<dt>Solution</dt> 
<dd> <pre>    use Inline 'C';
    use Data::Dumper;
    $hash_ref = load_data(&quot;./cartoon.txt&quot;);
    print Dumper $hash_ref;
    __END__
    __C__
    static int next_word(char**, char*);
    SV* load_data(char* file_name) {
      char buffer[100], word[100], * pos;
      AV* array;
      HV* hash = newHV();
      FILE* fh = fopen(file_name, &quot;r&quot;);
      while (fgets(pos = buffer, sizeof(buffer), fh)) {
        if (next_word(&amp;pos, word)) {
          array = newAV();
          hv_store(hash, word, strlen(word),
            newRV_noinc((SV*)array), 0);
          while (next_word(&amp;pos, word))
            av_push(array, newSVpvf(&quot;%s&quot;, word));
        }
      }
      fclose(fh);
      return newRV_noinc((SV*) hash);
    }
    static int next_word(char** text_ptr, char* word) {
      char* text = *text_ptr;
      while(*text != '\0' &amp;&amp;
            *text &lt;= ' ')
        text++;
      if (*text &lt;= ' ')
        return 0;
      while(*text != '\0' &amp;&amp;
            *text &gt; ' ') {
        *word++ = *text++;
      }
      *word = '\0';
      *text_ptr = text;
      return 1;
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This is one of the larger recipes. But when you consider the number of calories it has, it's not so bad. The function &quot;load_data&quot; takes the name of a file as it's input. The file &quot;cartoon.text&quot; might look like:  <pre>    flintstones fred barney
    jetsons     george jane elroy
    simpsons    homer marge bart
    </pre> <p>The function will read the file, parsing each line into words. Then it will create a new hash, whereby the first word in a line becomes a hash key and the remaining words are put into an array whose reference becomes the hash value. The output looks like this:</p>  <pre>    $VAR1 = {
              'flintstones' =&gt; [
                                 'fred',
                                 'barney'
                               ],
              'simpsons' =&gt; [
                              'homer',
                              'marge',
                              'bart'
                            ],
              'jetsons' =&gt; [
                             'george',
                             'jane',
                             'elroy'
                           ]
            };
    </pre> </dd> 
<dt>See Also</dt> 
<dd>See perlapi for information about the Perl5 internal API.</dd> 
<dt>Credits</dt> 
<dd>Al Danial &lt;alnd@pacbell.net&gt; requested a solution to this on comp.lang.perl.misc. He borrowed the idea from the &quot;Hash of Lists&quot; example in the Camel book.</dd>
</dl> <h2>JUST DESSERTS</h2> <h3>Win32</h3>
<dl> 
<dt>Problem</dt> 
<dd>How do I access Win32 DLL-s using Inline?</dd> 
<dt>Solution</dt> 
<dd> <pre>    use Inline C =&gt; DATA =&gt;
               LIBS =&gt; '-luser32';
    $text = &quot;@ARGV&quot; || 'Inline.pm works with MSWin32. Scary...';
    WinBox('Inline Text Box', $text);
    __END__
    __C__
    #include &lt;windows.h&gt;
    int WinBox(char* Caption, char* Text) {
      return MessageBoxA(0, Text, Caption, 0);
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This example runs on MS Windows. It makes a text box appear on the screen which contains a message of your choice. <p>The important thing is that its proof that you can use Inline to interact with Windows DLL-s. Very scary indeed. 8-o</p> <p>To use Inline on Windows with ActivePerl ( &lt;http://www.ActiveState.com&gt; )you'll need MS Visual Studio. You can also use the Cygwin environment,available at &lt;http://www.cygwin.com&gt; .</p> </dd> 
<dt>See Also</dt> 
<dd>See Inline-Support for more info on MSWin32 programming with Inline.</dd> 
<dt>Credits</dt> 
<dd>This example was adapted from some sample code written by Garrett Goebel &lt;garrett@scriptpro.com&gt;</dd>
</dl> <h3>Embedding Perl in C</h3>
<dl> 
<dt>Problem</dt> 
<dd>How do I use Perl from a regular C program?</dd> 
<dt>Solution</dt> 
<dd> <pre>    #!/usr/bin/cpr
    int main(void) {
      printf(&quot;Using Perl version %s from a C program!\n\n&quot;,
             CPR_eval(&quot;use Config; $Config{version};&quot;));
      CPR_eval(&quot;use Data::Dumper;&quot;);
      CPR_eval(&quot;print Dumper \\%INC;&quot;);
      return 0;
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>By using CPR. (C Perl Run) <p>This example uses another Inline module, &quot;Inline::CPR&quot;, available separately on CPAN. When you install this module it also installs a binary interpreter called &quot;/usr/bin/cpr&quot;. (The path may be different on your system)</p> <p>When you feed a C program to the CPR interpreter, it automatically compiles and runs your code using Inline. This gives you full access to the Perl internals. CPR also provides a set of easy to use C macros for calling Perl internals.</p> <p>This means that you can effectively &quot;run&quot; C source code by putting a CPR hashbang as the first line of your C program.</p> </dd> 
<dt>See Also</dt> 
<dd>See Inline::CPR for more information on using CPR. <p>&quot;Inline::CPR&quot; can be obtained from &lt;http://search.cpan.org/search?dist=Inline-CPR&gt;</p> </dd> 
<dt>Credits</dt> 
<dd>Randal Schwartz &lt;merlyn@stonehenge.com&gt;, Randolph Bentson &lt;bentson@grieg.holmsjoen.com&gt;, Richard Anderson &lt;starfire@zipcon.net&gt;, and Tim Maher &lt;tim@consultix-inc.com&gt; helped me figure out how to write a program that would work as a hashbang.</dd>
</dl> <h2>ENTERTAINING GUESTS</h2>
<p>As of version 0.30, Inline has the ability to work in cooperation with other modules that want to expose a C API of their own. The general syntax for doing this is:</p>

<pre>    use Inline with =&gt; 'Module';
    use Inline C =&gt; ... ;
</pre>
<p>This tells &quot;Module&quot; to pass configuration options to Inline. Options like typemaps, include paths, and external libraries, are all resolved automatically so you can just concentrate on writing the functions.</p> <h3>Event handling with Event</h3>
<dl> 
<dt>Problem</dt> 
<dd>You need to write a C callback for the Event module. Can this be done more easily with Inline?</dd> 
<dt>Solution</dt> 
<dd> <pre>    use Inline with =&gt; 'Event';
    Event-&gt;timer(desc     =&gt; 'Timer #1',
                 interval =&gt; 2,
                 cb       =&gt; \&amp;my_callback,
                );
    Event-&gt;timer(desc     =&gt; 'Timer #2',
                 interval =&gt; 3,
                 cb       =&gt; \&amp;my_callback,
                );
    print &quot;Starting...\n&quot;;
    Event::loop;
    use Inline C =&gt; &lt;&lt;'END';
    void my_callback(pe_event* event) {
      pe_timer * watcher = event-&gt;up;
      printf(&quot;%s\n\tEvent priority = %d\n\tWatcher priority = %d\n\n&quot;,
             SvPVX(watcher-&gt;base.desc),
             event-&gt;prio,
             watcher-&gt;base.prio
            );
    }
    END
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>The first line tells Inline to load the Event module. Inline then queries [Event} for configuration information. It gets the name and location of Event's header files, typemaps and shared objects. The parameters that Event returns look like:  <pre>    INC =&gt; &quot;-I $path/Event&quot;,
    TYPEMAPS =&gt; &quot;$path/Event/typemap&quot;,
    MYEXTLIB =&gt; &quot;$path/auto/Event/Event.$so&quot;,
    AUTO_INCLUDE =&gt; '#include &quot;EventAPI.h&quot;',
    BOOT =&gt; 'I_EVENT_API(&quot;Inline&quot;);',
    </pre> <p>Doing all of this automatically allows you, the programmer, to simply write a function that receives a pointer of type 'pe_event*'. This gives you access to the Event structure that was passed to you.</p> <p>In this example, I simply print values out of the structure. The Perl code defines 2 timer events which each invoke the same callback. The first one, every two seconds, and the second one, every three seconds.</p> <p>As of this writing, Event is one of a growing number of CPAN module that work in cooperation with Inline. Any Alien::Build module (e.g., Alien::OpenMP) works with Inline::C in this way, as does PDL.</p> </dd> 
<dt>See Also</dt> 
<dd>Read the Event documentation for more information. It contains a tutorial showing several examples of using Inline with Event.</dd> 
<dt>Credits</dt> 
<dd>Jochen Stenzel &lt;perl@jochen-stenzel.de&gt; originally came up with the idea of mixing Inline and Event. He also authored the Event tutorial. <p>Joshua Pritikin &lt;joshua.pritikin@db.com&gt; is the author of Event.</p> </dd>
</dl> <h2>FOOD FOR THOUGHT</h2> <h3>Calling C from both Perl and C</h3>
<dl> 
<dt>Problem</dt> 
<dd>I'd like to be able to call the same C function from both Perl and C. Also I like to define a C function that <b>doesn't</b> get bound to Perl. How do I do that?</dd> 
<dt>Solution</dt> 
<dd> <pre>    print &quot;9 + 5 = &quot;, add(9, 5), &quot;\n&quot;;
    print &quot;SQRT(9^2 + 5^2) = &quot;, pyth(9, 5), &quot;\n&quot;;
    print &quot;9 * 5 = &quot;, mult(9, 5), &quot;\n&quot;;
    use Inline C =&gt; &lt;&lt;'END_C';
    int add(int x, int y) {
      return x + y;
    }
    static int mult(int x, int y) {
      return x * y;
    }
    double pyth(int x, int y) {
      return sqrt(add(mult(x, x), mult(y, y)));
    }
    END_C
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>The program produces:  <pre>    9 + 5 = 14
    SQRT(9^2 + 5^2) = 10.295630140987
    Can't locate auto/main/mult.al in @INC ...
    </pre> <p>Every Inline function that is bound to Perl is also callable by C. You don't have to do anything special. Inline arranges it so that all the typemap code gets done by XS and is out of sight. By the time the C function receives control, everything has been converted from Perl to C.</p> <p>Of course if your function manipulates the Perl Stack, you probably don't want to call it from C (unless you <i>really</i> know what you're doing).</p> <p>If you declare a function as &quot;static&quot;, Inline won't bind it to Perl. That's why we were able to call mult() from C but the call failed from Perl.</p> </dd>
</dl> <h3>Calling Perl from C</h3>
<dl> 
<dt>Problem</dt> 
<dd>So now that I can call C from Perl, how do I call a Perl subroutine from an Inline C function.</dd> 
<dt>Solution</dt> 
<dd> <pre>    use Inline 'C';
    for(1..5) {
      c_func_1('This is the first line');
      c_func_2('This is the second line');
      print &quot;\n&quot;;
    }
    sub perl_sub_1 {
      print map &quot;$_\n&quot;, @_;
    }
    __DATA__
    __C__
    void c_func_2(SV* text) {
      dSP;
      ENTER;
      SAVETMPS;
      XPUSHs(sv_2mortal(newSVpvf(&quot;Plus an extra line&quot;)));
      PUTBACK;
      call_pv(&quot;perl_sub_1&quot;, G_DISCARD);
      FREETMPS;
      LEAVE;
    }
    void c_func_1(SV* text) {
      c_func_2(text);
    }
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>This demo previously made use of Inline Stack macros only - but that's not the correct way to do it. Instead, base the callbacks on the perlcall documentation (as we're now doing). <p>Actually, this program demonstrates calling a C function which calls another C function which in turn calls a Perl subroutine.</p> <p>The nice thing about Inline C functions is that you can call them from both Perl-space <b>and</b> C-space. That's because Inline creates a wrapper function around each C function. When you use Perl to call C you're actually calling that function's wrapper. The wrapper handles typemapping and Stack management, and then calls your C function.</p> <p>The first time we call &quot;c_func_1&quot; which calls &quot;c_func_2&quot;. The second time we call &quot;c_func_2&quot; directly. &quot;c_func_2&quot; calls the Perl subroutine (&quot;perl_sub_1&quot;) using the internal &quot;perl_call_pv&quot; function. It has to put arguments on the stack by hand. Since there is already one argument on the stack when we enter the function, the &quot;XPUSHs&quot; ( which is equivalent to an &quot;Inline_Stack_Push&quot; ) adds a second argument.</p> <p>We iterate through a 'for' loop 5 times just to demonstrate that things still work correctly when we do that. (This was where the previous rendition, making use solely of Inline Stack macros, fell down.)</p> </dd> 
<dt>See Also</dt> 
<dd>See Inline::C for more information about Stack macros. <p>See perlapi for more information about the Perl5 internal API.</p> </dd>
</dl> <h3>Evaling C</h3>
<dl> 
<dt>Problem</dt> 
<dd>I've totally lost my marbles and I want to generate C code at run time, and &quot;eval&quot; it into Perl. How do I do this?</dd> 
<dt>Solution</dt> 
<dd> <pre>    use Inline;
    use Code::Generator;
    my $c_code = generate('foo_function');
    Inline-&gt;bind(C =&gt; $c_code);
    foo_function(1, 2, 3);
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>I can't think of a real life application where you would want to generate C code on the fly, but at least I know how I would do it. :) <p>The bind() function of Inline let's you bind (compile<i>load</i>execute) C functions at run time. It takes all of the same arguments as &quot;use Inline C=&gt; ...&quot;.</p> <p>The nice thing is that once a particular snippet is compiled, it remains cached so that it doesn't need to be compiled again. I can imagine that someday a mad scientist will dream up a self generating modeling system that would run faster and faster over time.</p> <p>If you know such a person, have them drop me a line.</p> </dd>
</dl> <h3>Providing a pure perl alternative</h3>
<dl> 
<dt>Problem</dt> 
<dd>I want to write a script that will use a C subroutine if Inline::C is installed, but will otherwise use an equivalent pure perl subroutine if Inline::C is not already installed. How do I do this?</dd> 
<dt>Solution</dt> 
<dd> <pre>    use strict;
    use warnings;
    eval {
      require Inline;
      Inline-&gt;import (C =&gt; Config =&gt;
                      BUILD_NOISY =&gt; 1);
      Inline-&gt;import (C =&gt;&lt;&lt;'EOC');
      int foo() {
        warn(&quot;Using Inline\n&quot;);
        return 42;
      }
    EOC
    };
    if ($@) {
      *foo =\&amp;bar;
    }
    sub bar {
      warn(&quot;Using Pure Perl Implementation\n&quot;);
      return 42;
    }
    my $x = foo();
    print &quot;$x\n&quot;;
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>If Inline::C is installed and functioning properly, the C sub foo is called by the perl code. Otherwise, $@ gets set, and the equivalent pure perl function bar is instead called. <p>Note, too, that the pure perl sub bar can still be explicitly called even if Inline::C is available.</p> </dd>
</dl> <h3>Accessing Fortran subs using Inline::C</h3>
<dl> 
<dt>Problem</dt> 
<dd>I've been given a neat little sub written in fortran that takes, as its args, two integers and returns their product. And I would like to use that sub as is from Inline::C. By way of example, let's say that the fortran source file is named 'prod.f', and that it looks like this:  <pre>    integer function sqarea(r,s)
    integer r, s
    sqarea = r*s
    return
    end
    </pre> </dd> 
<dt>Solution</dt> 
<dd>We can't access that code directly, but we can compile it into a library which we <b>can</b> then access from Inline::C. Using gcc we could run:  <pre>    gfortran -c prod.f -o prod.o
    ar cru libprod.a prod.o
    </pre> <p>The function is then accessible as follows:</p>  <pre>    use warnings;
    use Inline C =&gt; Config =&gt;
      LIBS =&gt; '-L/full/path/to/libprod_location -lprod -lgfortran';
    use Inline C =&gt; &lt;&lt;'  EOC';
    int wrap_sqarea(int a, int b) {
      return sqarea_(&amp;a, &amp;b);
    }
    EOC
    $x = 15;
    $y = $x + 3;
    $ret = wrap_sqarea($x, $y);
    print &quot;Product of $x and $y is $ret\n&quot;;
    </pre> </dd> 
<dt>Discussion</dt> 
<dd>Note firstly that, although the function is specified as 'sqarea' in the source file, gfortran appends an underscore to the name when the source is compiled. (I don't know if <b>all</b> fortran compilers do this.) Therefore Inline::C needs to call the function as 'sqarea_'. <p>Secondly, because fortran subs pass args by reference, we need to pass the <b>addresses</b> of the two integer args to <b>sqarea()</b> when we call it from our Inline::C sub.</p> <p>If using g77 instead of gfortran, the only necessary change is that we specify '-lg2c' instead of '-lgfortran' in our 'LIBS' setting.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For generic information about Inline, see Inline.</p>
<p>For information about using Inline with C see Inline::C.</p>
<p>For information on supported languages and platforms see Inline-Support.</p>
<p>For information on writing your own Inline language support module, see Inline-API.</p>
<p>Inline's mailing list is inline@perl.org</p>
<p>To subscribe, send email to inline-subscribe@perl.org</p> <h2>AUTHORS</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p>
<p>Sisyphus &lt;sisyphus@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2000-2022. Ingy döt Net.</p>
<p>Copyright 2008, 2010-2014. Sisyphus.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
