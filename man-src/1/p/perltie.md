---

title: "perltie(1)"
name: "perltie"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perltie/"
description: "perltie – how to hide an object class in a simple variable"
---

<p>perltie – how to hide an object class in a simple variable</p> <h2>SYNOPSIS</h2>
<pre><code> tie VARIABLE, CLASSNAME, LIST
 $object = tied VARIABLE
 untie VARIABLE</code></pre><h2>DESCRIPTION</h2>
<p>Prior to release 5.0 of Perl, a programmer could use <b>dbmopen()</b> to connect an on-disk database in the standard Unix <b>dbm</b>(3x) format magically to a %HASH in their program. However, their Perl was either built with one particular dbm library or another, but not both, and you couldn't extend this mechanism to other packages or types of variables.</p>
<p>Now you can.</p>
<p>The <b>tie()</b> function binds a variable to a class (package) that will provide the implementation for access methods for that variable. Once this magic has been performed, accessing a tied variable automatically triggers method calls in the proper class. The complexity of the class is hidden behind magic methods calls. The method names are in ALL CAPS, which is a convention that Perl uses to indicate that they're called implicitly rather than explicitly--just like the <b>BEGIN()</b> and <b>END()</b> functions.</p>
<p>In the <b>tie()</b> call, &quot;VARIABLE&quot; is the name of the variable to be enchanted. &quot;CLASSNAME&quot; is the name of a class implementing objects of the correct type. Any additional arguments in the &quot;LIST&quot; are passed to the appropriate constructor method for that class--meaning <b>TIESCALAR()</b>, <b>TIEARRAY()</b>, <b>TIEHASH()</b>, or <b>TIEHANDLE()</b>. (Typically these are arguments such as might be passed to the <b>dbminit()</b> function of C.) The object returned by the &quot;new&quot; method is also returned by the <b>tie()</b> function, which would be useful if you wanted to access other methods in &quot;CLASSNAME&quot;. (You don't actually have to return a reference to a right &quot;type&quot; (e.g., HASH or &quot;CLASSNAME&quot;) so long as it's a properly blessed object.) You can also retrieve a reference to the underlying object using the <b>tied()</b> function.</p>
<p>Unlike <b>dbmopen()</b>, the <b>tie()</b> function will not &quot;use&quot; or &quot;require&quot; a module for you--you need to do that explicitly yourself.</p> <h3>Tying Scalars</h3>
<p>A class implementing a tied scalar should define the following methods: TIESCALAR, FETCH, STORE, and possibly UNTIE and/or DESTROY.</p>
<p>Let's look at each in turn, using as an example a tie class for scalars that allows the user to do something like:</p>

<pre>    tie $his_speed, 'Nice', getppid();
    tie $my_speed,  'Nice', $$;
</pre>
<p>And now whenever either of those variables is accessed, its current system priority is retrieved and returned. If those variables are set, then the process's priority is changed!</p>
<p>We'll use Jarkko Hietaniemi &lt;<i>jhi@iki.fi</i>&gt;'s BSD::Resource class (not included) to access the PRIO_PROCESS, PRIO_MIN, and PRIO_MAX constants from your system, as well as the <b>getpriority()</b> and <b>setpriority()</b> system calls. Here's the preamble of the class.</p>

<pre>    package Nice;
    use Carp;
    use BSD::Resource;
    use strict;
    $Nice::DEBUG = 0 unless defined $Nice::DEBUG;
</pre>
<dl> 
<dt>TIESCALAR classname, LIST</dt> 
<dd>This is the constructor for the class. That means it is expected to return a blessed reference to a new scalar (probably anonymous) that it's creating. For example:  <pre> sub TIESCALAR {
     my $class = shift;
     my $pid = shift || $$; # 0 means me
     if ($pid !~ /^\d+$/) {
         carp &quot;Nice::Tie::Scalar got non-numeric pid $pid&quot; if $^W;
         return undef;
     }
     unless (kill 0, $pid) { # EPERM or ERSCH, no doubt
         carp &quot;Nice::Tie::Scalar got bad pid $pid: $!&quot; if $^W;
         return undef;
     }
     return bless \$pid, $class;
 }
    </pre> <p>This tie class has chosen to return an error rather than raising an exception if its constructor should fail. While this is how <b>dbmopen()</b> works, other classes may well not wish to be so forgiving. It checks the global variable $^W to see whether to emit a bit of noise anyway.</p> </dd> 
<dt>FETCH this</dt> 
<dd>This method will be triggered every time the tied variable is accessed (read). It takes no arguments beyond its self reference, which is the object representing the scalar we're dealing with. Because in this case we're using just a SCALAR ref for the tied scalar object, a simple $$self allows the method to get at the real value stored there. In our example below, that real value is the process ID to which we've tied our variable.  <pre>    sub FETCH {
        my $self = shift;
        confess &quot;wrong type&quot; unless ref $self;
        croak &quot;usage error&quot; if @_;
        my $nicety;
        local($!) = 0;
        $nicety = getpriority(PRIO_PROCESS, $$self);
        if ($!) { croak &quot;getpriority failed: $!&quot; }
        return $nicety;
    }
    </pre> <p>This time we've decided to blow up (raise an exception) if the renice fails--there's no place for us to return an error otherwise, and it's probably the right thing to do.</p> </dd> 
<dt>STORE this, value</dt> 
<dd>This method will be triggered every time the tied variable is set (assigned). Beyond its self reference, it also expects one (and only one) argument: the new value the user is trying to assign. Don't worry about returning a value from STORE; the semantic of assignment returning the assigned value is implemented with FETCH.  <pre> sub STORE {
     my $self = shift;
     confess &quot;wrong type&quot; unless ref $self;
     my $new_nicety = shift;
     croak &quot;usage error&quot; if @_;
     if ($new_nicety &lt; PRIO_MIN) {
         carp sprintf
           &quot;WARNING: priority %d less than minimum system priority %d&quot;,
               $new_nicety, PRIO_MIN if $^W;
         $new_nicety = PRIO_MIN;
     }
     if ($new_nicety &gt; PRIO_MAX) {
         carp sprintf
           &quot;WARNING: priority %d greater than maximum system priority %d&quot;,
               $new_nicety, PRIO_MAX if $^W;
         $new_nicety = PRIO_MAX;
     }
     unless (defined setpriority(PRIO_PROCESS,
                                 $$self,
                                 $new_nicety))
     {
         confess &quot;setpriority failed: $!&quot;;
     }
 }
    </pre> </dd> 
<dt>UNTIE this</dt> 
<dd>This method will be triggered when the &quot;untie&quot; occurs. This can be useful if the class needs to know when no further calls will be made. (Except DESTROY of course.) See &quot;The &quot;untie&quot; Gotcha&quot; below for more details.</dd> 
<dt>DESTROY this</dt> 
<dd>This method will be triggered when the tied variable needs to be destructed. As with other object classes, such a method is seldom necessary, because Perl deallocates its moribund object's memory for you automatically--this isn't C++, you know. We'll use a DESTROY method here for debugging purposes only.  <pre>    sub DESTROY {
        my $self = shift;
        confess &quot;wrong type&quot; unless ref $self;
        carp &quot;[ Nice::DESTROY pid $$self ]&quot; if $Nice::DEBUG;
    }
    </pre> </dd>
</dl>
<p>That's about all there is to it. Actually, it's more than all there is to it, because we've done a few nice things here for the sake of completeness, robustness, and general aesthetics. Simpler TIESCALAR classes are certainly possible.</p> <h3>Tying Arrays</h3>
<p>A class implementing a tied ordinary array should define the following methods: TIEARRAY, FETCH, STORE, FETCHSIZE, STORESIZE, CLEAR and perhaps UNTIE and/or DESTROY.</p>
<p>FETCHSIZE and STORESIZE are used to provide $#array and equivalent scalar(@array) access.</p>
<p>The methods POP, PUSH, SHIFT, UNSHIFT, SPLICE, DELETE, and EXISTS are required if the perl operator with the corresponding (but lowercase) name is to operate on the tied array. The <b>Tie::Array</b> class can be used as a base class to implement the first five of these in terms of the basic methods above. The default implementations of DELETE and EXISTS in <b>Tie::Array</b> simply &quot;croak&quot;.</p>
<p>In addition EXTEND will be called when perl would have pre-extended allocation in a real array.</p>
<p>For this discussion, we'll implement an array whose elements are a fixed size at creation. If you try to create an element larger than the fixed size, you'll take an exception. For example:</p>

<pre>    use FixedElem_Array;
    tie @array, 'FixedElem_Array', 3;
    $array[0] = 'cat';  # ok.
    $array[1] = 'dogs'; # exception, length('dogs') &gt; 3.
</pre>
<p>The preamble code for the class is as follows:</p>

<pre>    package FixedElem_Array;
    use Carp;
    use strict;
</pre>
<dl> 
<dt>TIEARRAY classname, LIST</dt> 
<dd>This is the constructor for the class. That means it is expected to return a blessed reference through which the new array (probably an anonymous ARRAY ref) will be accessed. <p>In our example, just to show you that you don't <i>really</i> have to return an ARRAY reference, we'll choose a HASH reference to represent our object. A HASH works out well as a generic record type: the &quot;{ELEMSIZE}&quot; field will store the maximum element size allowed, and the &quot;{ARRAY}&quot; field will hold the true ARRAY ref. If someone outside the class tries to dereference the object returned (doubtless thinking it is an ARRAY ref), they'll blow up. This just goes to show you that you should respect an object's privacy.</p>  <pre>    sub TIEARRAY {
      my $class    = shift;
      my $elemsize = shift;
      if ( @_ || $elemsize =~ /\D/ ) {
        croak &quot;usage: tie ARRAY, '&quot; . __PACKAGE__ . &quot;', elem_size&quot;;
      }
      return bless {
        ELEMSIZE =&gt; $elemsize,
        ARRAY    =&gt; [],
      }, $class;
    }
    </pre> </dd> 
<dt>FETCH this, index</dt> 
<dd>This method will be triggered every time an individual element the tied array is accessed (read). It takes one argument beyond its self reference: the index whose value we're trying to fetch.  <pre>    sub FETCH {
      my $self  = shift;
      my $index = shift;
      return $self-&gt;{ARRAY}-&gt;[$index];
    }
    </pre> <p>If a negative array index is used to read from an array, the index will be translated to a positive one internally by calling FETCHSIZE before being passed to FETCH. You may disable this feature by assigning a true value to the variable $NEGATIVE_INDICES in the tied array class.</p> <p>As you may have noticed, the name of the FETCH method (et al.) is the same for all accesses, even though the constructors differ in names (TIESCALAR vs TIEARRAY). While in theory you could have the same class servicing several tied types, in practice this becomes cumbersome, and it's easiest to keep them at simply one tie type per class.</p> </dd> 
<dt>STORE this, index, value</dt> 
<dd>This method will be triggered every time an element in the tied array is set (written). It takes two arguments beyond its self reference: the index at which we're trying to store something and the value we're trying to put there. <p>In our example, &quot;undef&quot; is really &quot;$self-&gt;{ELEMSIZE}&quot; number of spaces so we have a little more work to do here:</p>  <pre> sub STORE {
   my $self = shift;
   my( $index, $value ) = @_;
   if ( length $value &gt; $self-&gt;{ELEMSIZE} ) {
     croak &quot;length of $value is greater than $self-&gt;{ELEMSIZE}&quot;;
   }
   # fill in the blanks
   $self-&gt;STORESIZE( $index ) if $index &gt; $self-&gt;FETCHSIZE();
   # right justify to keep element size for smaller elements
   $self-&gt;{ARRAY}-&gt;[$index] = sprintf &quot;%$self-&gt;{ELEMSIZE}s&quot;, $value;
 }
    </pre> <p>Negative indexes are treated the same as with FETCH.</p> </dd> 
<dt>FETCHSIZE this</dt> 
<dd>Returns the total number of items in the tied array associated with object <i>this</i>. (Equivalent to scalar(@array)). For example:  <pre>    sub FETCHSIZE {
      my $self = shift;
      return scalar $self-&gt;{ARRAY}-&gt;@*;
    }
    </pre> </dd> 
<dt>STORESIZE this, count</dt> 
<dd>Sets the total number of items in the tied array associated with object <i>this</i> to be <i>count</i>. If this makes the array larger then class's mapping of &quot;undef&quot; should be returned for new positions. If the array becomes smaller then entries beyond count should be deleted. <p>In our example, 'undef' is really an element containing &quot;$self-&gt;{ELEMSIZE}&quot; number of spaces. Observe:</p>  <pre>    sub STORESIZE {
      my $self  = shift;
      my $count = shift;
      if ( $count &gt; $self-&gt;FETCHSIZE() ) {
        foreach ( $count - $self-&gt;FETCHSIZE() .. $count ) {
          $self-&gt;STORE( $_, '' );
        }
      } elsif ( $count &lt; $self-&gt;FETCHSIZE() ) {
        foreach ( 0 .. $self-&gt;FETCHSIZE() - $count - 2 ) {
          $self-&gt;POP();
        }
      }
    }
    </pre> </dd> 
<dt>EXTEND this, count</dt> 
<dd>Informative call that array is likely to grow to have <i>count</i> entries. Can be used to optimize allocation. This method need do nothing. <p>In our example there is no reason to implement this method, so we leave it as a no-op. This method is only relevant to tied array implementations where there is the possibility of having the allocated size of the array be larger than is visible to a perl programmer inspecting the size of the array. Many tied array implementations will have no reason to implement it.</p>  <pre>    sub EXTEND {   
      my $self  = shift;
      my $count = shift;
      # nothing to see here, move along.
    }
    </pre> <p><b>NOTE:</b> It is generally an error to make this equivalent to STORESIZE. Perl may from time to time call EXTEND without wanting to actually change the array size directly. Any tied array should function correctly if this method is a no-op, even if perhaps they might not be as efficient as they would if this method was implemented.</p> </dd> 
<dt>EXISTS this, key</dt> 
<dd>Verify that the element at index <i>key</i> exists in the tied array <i>this</i>. <p>In our example, we will determine that if an element consists of &quot;$self-&gt;{ELEMSIZE}&quot; spaces only, it does not exist:</p>  <pre> sub EXISTS {
   my $self  = shift;
   my $index = shift;
   return 0 if ! defined $self-&gt;{ARRAY}-&gt;[$index] ||
               $self-&gt;{ARRAY}-&gt;[$index] eq ' ' x $self-&gt;{ELEMSIZE};
   return 1;
 }
    </pre> </dd> 
<dt>DELETE this, key</dt> 
<dd>Delete the element at index <i>key</i> from the tied array <i>this</i>. <p>In our example, a deleted item is &quot;$self-&gt;{ELEMSIZE}&quot; spaces:</p>  <pre>    sub DELETE {
      my $self  = shift;
      my $index = shift;
      return $self-&gt;STORE( $index, '' );
    }
    </pre> </dd> 
<dt>CLEAR this</dt> 
<dd>Clear (remove, delete, ...) all values from the tied array associated with object <i>this</i>. For example:  <pre>    sub CLEAR {
      my $self = shift;
      return $self-&gt;{ARRAY} = [];
    }
    </pre> </dd> 
<dt>PUSH this, LIST</dt> 
<dd>Append elements of <i>LIST</i> to the array. For example:  <pre>    sub PUSH {  
      my $self = shift;
      my @list = @_;
      my $last = $self-&gt;FETCHSIZE();
      $self-&gt;STORE( $last + $_, $list[$_] ) foreach 0 .. $#list;
      return $self-&gt;FETCHSIZE();
    }
    </pre> </dd> 
<dt>POP this</dt> 
<dd>Remove last element of the array and return it. For example:  <pre>    sub POP {
      my $self = shift;
      return pop $self-&gt;{ARRAY}-&gt;@*;
    }
    </pre> </dd> 
<dt>SHIFT this</dt> 
<dd>Remove the first element of the array (shifting other elements down) and return it. For example:  <pre>    sub SHIFT {
      my $self = shift;
      return shift $self-&gt;{ARRAY}-&gt;@*;
    }
    </pre> </dd> 
<dt>UNSHIFT this, LIST</dt> 
<dd>Insert LIST elements at the beginning of the array, moving existing elements up to make room. For example:  <pre>    sub UNSHIFT {
      my $self = shift;
      my @list = @_;
      my $size = scalar( @list );
      # make room for our list
      $self-&gt;{ARRAY}[ $size .. $self-&gt;{ARRAY}-&gt;$#* + $size ]-&gt;@*
       = $self-&gt;{ARRAY}-&gt;@*
      $self-&gt;STORE( $_, $list[$_] ) foreach 0 .. $#list;
    }
    </pre> </dd> 
<dt>SPLICE this, offset, length, LIST</dt> 
<dd>Perform the equivalent of &quot;splice&quot; on the array. <p><i>offset</i> is optional and defaults to zero, negative values count back from the end of the array.</p> <p><i>length</i> is optional and defaults to rest of the array.</p> <p><i>LIST</i> may be empty.</p> <p>Returns a list of the original <i>length</i> elements at <i>offset</i>.</p> <p>In our example, we'll use a little shortcut if there is a <i>LIST</i>:</p>  <pre>    sub SPLICE {
      my $self   = shift;
      my $offset = shift || 0;
      my $length = shift || $self-&gt;FETCHSIZE() - $offset;
      my @list   = (); 
      if ( @_ ) {
        tie @list, __PACKAGE__, $self-&gt;{ELEMSIZE};
        @list   = @_;
      }
      return splice $self-&gt;{ARRAY}-&gt;@*, $offset, $length, @list;
    }
    </pre> </dd> 
<dt>UNTIE this</dt> 
<dd>Will be called when &quot;untie&quot; happens. (See &quot;The &quot;untie&quot; Gotcha&quot; below.)</dd> 
<dt>DESTROY this</dt> 
<dd>This method will be triggered when the tied variable needs to be destructed. As with the scalar tie class, this is almost never needed in a language that does its own garbage collection, so this time we'll just leave it out.</dd>
</dl> <h3>Tying Hashes</h3>
<p>Hashes were the first Perl data type to be tied (see <b>dbmopen()</b>). A class implementing a tied hash should define the following methods: TIEHASH is the constructor. FETCH and STORE access the key and value pairs. EXISTS reports whether a key is present in the hash, and DELETE deletes one. CLEAR empties the hash by deleting all the key and value pairs. FIRSTKEY and NEXTKEY implement the <b>keys()</b> and <b>each()</b> functions to iterate over all the keys. SCALAR is triggered when the tied hash is evaluated in scalar context, and in 5.28 onwards, by &quot;keys&quot; in boolean context. UNTIE is called when &quot;untie&quot; happens, and DESTROY is called when the tied variable is garbage collected.</p>
<p>If this seems like a lot, then feel free to inherit from merely the standard Tie::StdHash module for most of your methods, redefining only the interesting ones. See Tie::Hash for details.</p>
<p>Remember that Perl distinguishes between a key not existing in the hash, and the key existing in the hash but having a corresponding value of &quot;undef&quot;. The two possibilities can be tested with the exists() and defined() functions.</p>
<p>Here's an example of a somewhat interesting tied hash class: it gives you a hash representing a particular user's dot files. You index into the hash with the name of the file (minus the dot) and you get back that dot file's contents. For example:</p>

<pre>    use DotFiles;
    tie %dot, 'DotFiles';
    if ( $dot{profile} =~ /MANPATH/ ||
         $dot{login}   =~ /MANPATH/ ||
         $dot{cshrc}   =~ /MANPATH/    )
    {
        print &quot;you seem to set your MANPATH\n&quot;;
    }
</pre>
<p>Or here's another sample of using our tied class:</p>

<pre>    tie %him, 'DotFiles', 'daemon';
    foreach $f ( keys %him ) {
        printf &quot;daemon dot file %s is size %d\n&quot;,
            $f, length $him{$f};
    }
</pre>
<p>In our tied hash DotFiles example, we use a regular hash for the object containing several important fields, of which only the &quot;{LIST}&quot; field will be what the user thinks of as the real hash.</p>
<dl> 
<dt>USER</dt> 
<dd>whose dot files this object represents</dd> 
<dt>HOME</dt> 
<dd>where those dot files live</dd> 
<dt>CLOBBER</dt> 
<dd>whether we should try to change or remove those dot files</dd> 
<dt>LIST</dt> 
<dd>the hash of dot file names and content mappings</dd>
</dl>
<p>Here's the start of <i>Dotfiles.pm</i>:</p>

<pre>    package DotFiles;
    use Carp;
    sub whowasi { (caller(1))[3] . '()' }
    my $DEBUG = 0;
    sub debug { $DEBUG = @_ ? shift : 1 }
</pre>
<p>For our example, we want to be able to emit debugging info to help in tracing during development. We keep also one convenience function around internally to help print out warnings; <b>whowasi()</b> returns the function name that calls it.</p>
<p>Here are the methods for the DotFiles tied hash.</p>
<dl> 
<dt>TIEHASH classname, LIST</dt> 
<dd>This is the constructor for the class. That means it is expected to return a blessed reference through which the new object (probably but not necessarily an anonymous hash) will be accessed. <p>Here's the constructor:</p>  <pre>    sub TIEHASH {
        my $class = shift;
        my $user = shift || $&gt;;
        my $dotdir = shift || '';
        croak &quot;usage: @{[&amp;whowasi]} [USER [DOTDIR]]&quot; if @_;
        $user = getpwuid($user) if $user =~ /^\d+$/;
        my $dir = (getpwnam($user))[7]
                || croak &quot;@{[&amp;whowasi]}: no user $user&quot;;
        $dir .= &quot;/$dotdir&quot; if $dotdir;
        my $node = {
            USER    =&gt; $user,
            HOME    =&gt; $dir,
            LIST    =&gt; {},
            CLOBBER =&gt; 0,
        };
        opendir(DIR, $dir)
                || croak &quot;@{[&amp;whowasi]}: can't opendir $dir: $!&quot;;
        foreach $dot ( grep /^\./ &amp;&amp; -f &quot;$dir/$_&quot;, readdir(DIR)) {
            $dot =~ s/^\.//;
            $node-&gt;{LIST}{$dot} = undef;
        }
        closedir DIR;
        return bless $node, $class;
    }
    </pre> <p>It's probably worth mentioning that if you're going to filetest the return values out of a readdir, you'd better prepend the directory in question. Otherwise, because we didn't <b>chdir()</b> there, it would have been testing the wrong file.</p> </dd> 
<dt>FETCH this, key</dt> 
<dd>This method will be triggered every time an element in the tied hash is accessed (read). It takes one argument beyond its self reference: the key whose value we're trying to fetch. <p>Here's the fetch for our DotFiles example.</p>  <pre>    sub FETCH {
        carp &amp;whowasi if $DEBUG;
        my $self = shift;
        my $dot = shift;
        my $dir = $self-&gt;{HOME};
        my $file = &quot;$dir/.$dot&quot;;
        unless (exists $self-&gt;{LIST}-&gt;{$dot} || -f $file) {
            carp &quot;@{[&amp;whowasi]}: no $dot file&quot; if $DEBUG;
            return undef;
        }
        if (defined $self-&gt;{LIST}-&gt;{$dot}) {
            return $self-&gt;{LIST}-&gt;{$dot};
        } else {
            return $self-&gt;{LIST}-&gt;{$dot} = `cat $dir/.$dot`;
        }
    }
    </pre> <p>It was easy to write by having it call the Unix <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) command, but it would probably be more portable to open the file manually (and somewhat more efficient). Of course, because dot files are a Unixy concept, we're not that concerned.</p> </dd> 
<dt>STORE this, key, value</dt> 
<dd>This method will be triggered every time an element in the tied hash is set (written). It takes two arguments beyond its self reference: the index at which we're trying to store something, and the value we're trying to put there. <p>Here in our DotFiles example, we'll be careful not to let them try to overwrite the file unless they've called the <b>clobber()</b> method on the original object reference returned by <b>tie()</b>.</p>  <pre>    sub STORE {
        carp &amp;whowasi if $DEBUG;
        my $self = shift;
        my $dot = shift;
        my $value = shift;
        my $file = $self-&gt;{HOME} . &quot;/.$dot&quot;;
        my $user = $self-&gt;{USER};
        croak &quot;@{[&amp;whowasi]}: $file not clobberable&quot;
            unless $self-&gt;{CLOBBER};
        open(my $f, '&gt;', $file) || croak &quot;can't open $file: $!&quot;;
        print $f $value;
        close($f);
    }
    </pre> <p>If they wanted to clobber something, they might say:</p>  <pre>    $ob = tie %daemon_dots, 'daemon';
    $ob-&gt;clobber(1);
    $daemon_dots{signature} = &quot;A true daemon\n&quot;;
    </pre> <p>Another way to lay hands on a reference to the underlying object is to use the <b>tied()</b> function, so they might alternately have set clobber using:</p>  <pre>    tie %daemon_dots, 'daemon';
    tied(%daemon_dots)-&gt;clobber(1);
    </pre> <p>The clobber method is simply:</p>  <pre>    sub clobber {
        my $self = shift;
        $self-&gt;{CLOBBER} = @_ ? shift : 1;
    }
    </pre> </dd> 
<dt>DELETE this, key</dt> 
<dd>This method is triggered when we remove an element from the hash, typically by using the <b>delete()</b> function. Again, we'll be careful to check whether they really want to clobber files.  <pre> sub DELETE   {
     carp &amp;whowasi if $DEBUG;
     my $self = shift;
     my $dot = shift;
     my $file = $self-&gt;{HOME} . &quot;/.$dot&quot;;
     croak &quot;@{[&amp;whowasi]}: won't remove file $file&quot;
         unless $self-&gt;{CLOBBER};
     delete $self-&gt;{LIST}-&gt;{$dot};
     my $success = unlink($file);
     carp &quot;@{[&amp;whowasi]}: can't unlink $file: $!&quot; unless $success;
     $success;
 }
    </pre> <p>The value returned by DELETE becomes the return value of the call to <b>delete()</b>. If you want to emulate the normal behavior of <b>delete()</b>, you should return whatever FETCH would have returned for this key. In this example, we have chosen instead to return a value which tells the caller whether the file was successfully deleted.</p> </dd> 
<dt>CLEAR this</dt> 
<dd>This method is triggered when the whole hash is to be cleared, usually by assigning the empty list to it. <p>In our example, that would remove all the user's dot files! It's such a dangerous thing that they'll have to set CLOBBER to something higher than 1 to make it happen.</p>  <pre> sub CLEAR    {
     carp &amp;whowasi if $DEBUG;
     my $self = shift;
     croak &quot;@{[&amp;whowasi]}: won't remove all dot files for $self-&gt;{USER}&quot;
         unless $self-&gt;{CLOBBER} &gt; 1;
     my $dot;
     foreach $dot ( keys $self-&gt;{LIST}-&gt;%* ) {
         $self-&gt;DELETE($dot);
     }
 }
    </pre> </dd> 
<dt>EXISTS this, key</dt> 
<dd>This method is triggered when the user uses the <b>exists()</b> function on a particular hash. In our example, we'll look at the &quot;{LIST}&quot; hash element for this:  <pre>    sub EXISTS   {
        carp &amp;whowasi if $DEBUG;
        my $self = shift;
        my $dot = shift;
        return exists $self-&gt;{LIST}-&gt;{$dot};
    }
    </pre> </dd> 
<dt>FIRSTKEY this</dt> 
<dd>This method will be triggered when the user is going to iterate through the hash, such as via a <b>keys()</b>, <b>values()</b>, or <b>each()</b> call.  <pre>    sub FIRSTKEY {
        carp &amp;whowasi if $DEBUG;
        my $self = shift;
        my $x = keys $self-&gt;{LIST}-&gt;%*;  # reset each() iterator
        each $self-&gt;{LIST}-&gt;%*
    }
    </pre> <p>FIRSTKEY is always called in scalar context and it should just return the first key. <b>values()</b>, and <b>each()</b> in list context, will call FETCH for the returned keys.</p> </dd> 
<dt>NEXTKEY this, lastkey</dt> 
<dd>This method gets triggered during a <b>keys()</b>, <b>values()</b>, or <b>each()</b> iteration. It has a second argument which is the last key that had been accessed. This is useful if you're caring about ordering or calling the iterator from more than one sequence, or not really storing things in a hash anywhere. <p>NEXTKEY is always called in scalar context and it should just return the next key. <b>values()</b>, and <b>each()</b> in list context, will call FETCH for the returned keys.</p> <p>For our example, we're using a real hash so we'll do just the simple thing, but we'll have to go through the LIST field indirectly.</p>  <pre>    sub NEXTKEY  {
        carp &amp;whowasi if $DEBUG;
        my $self = shift;
        return each $self-&gt;{LIST}-&gt;%*
    }
    </pre> <p>If the object underlying your tied hash isn't a real hash and you don't have &quot;each&quot; available, then you should return &quot;undef&quot; or the empty list once you've reached the end of your list of keys. See &quot;each's own documentation&quot; for more details.</p> </dd> 
<dt>SCALAR this</dt> 
<dd>This is called when the hash is evaluated in scalar context, and in 5.28 onwards, by &quot;keys&quot; in boolean context. In order to mimic the behaviour of untied hashes, this method must return a value which when used as boolean, indicates whether the tied hash is considered empty. If this method does not exist, perl will make some educated guesses and return true when the hash is inside an iteration. If this isn't the case, FIRSTKEY is called, and the result will be a false value if FIRSTKEY returns the empty list, true otherwise. <p>However, you should <b>not</b> blindly rely on perl always doing the right thing. Particularly, perl will mistakenly return true when you clear the hash by repeatedly calling DELETE until it is empty. You are therefore advised to supply your own SCALAR method when you want to be absolutely sure that your hash behaves nicely in scalar context.</p> <p>In our example we can just call &quot;scalar&quot; on the underlying hash referenced by &quot;$self-&gt;{LIST}&quot;:</p>  <pre>    sub SCALAR {
        carp &amp;whowasi if $DEBUG;
        my $self = shift;
        return scalar $self-&gt;{LIST}-&gt;%*
    }
    </pre> <p>NOTE: In perl 5.25 the behavior of scalar %hash on an untied hash changed to return the count of keys. Prior to this it returned a string containing information about the bucket setup of the hash. See &quot;bucket_ratio&quot; in Hash::Util for a backwards compatibility path.</p> </dd> 
<dt>UNTIE this</dt> 
<dd>This is called when &quot;untie&quot; occurs. See &quot;The &quot;untie&quot; Gotcha&quot; below.</dd> 
<dt>DESTROY this</dt> 
<dd>This method is triggered when a tied hash is about to go out of scope. You don't really need it unless you're trying to add debugging or have auxiliary state to clean up. Here's a very simple function:  <pre>    sub DESTROY  {
        carp &amp;whowasi if $DEBUG;
    }
    </pre> </dd>
</dl>
<p>Note that functions such as <b>keys()</b> and <b>values()</b> may return huge lists when used on large objects, like DBM files. You may prefer to use the <b>each()</b> function to iterate over such. Example:</p>

<pre>    # print out history file offsets
    use NDBM_File;
    tie(%HIST, 'NDBM_File', '/usr/lib/news/history', 1, 0);
    while (($key,$val) = each %HIST) {
        print $key, ' = ', unpack('L',$val), &quot;\n&quot;;
    }
    untie(%HIST);
</pre> <h3>Tying FileHandles</h3>
<p>This is partially implemented now.</p>
<p>A class implementing a tied filehandle should define the following methods: TIEHANDLE, at least one of PRINT, PRINTF, WRITE, READLINE, GETC, READ, and possibly CLOSE, UNTIE and DESTROY. The class can also provide: BINMODE, OPEN, EOF, FILENO, SEEK, TELL - if the corresponding perl operators are used on the handle.</p>
<p>When STDERR is tied, its PRINT method will be called to issue warnings and error messages. This feature is temporarily disabled during the call, which means you can use warn() inside PRINT without starting a recursive loop. And just like &quot;__WARN__&quot; and &quot;__DIE__&quot; handlers, STDERR's PRINT method may be called to report parser errors, so the caveats mentioned under &quot;%SIG&quot; in perlvar apply.</p>
<p>All of this is especially useful when perl is embedded in some other program, where output to STDOUT and STDERR may have to be redirected in some special way. See nvi and the Apache module for examples.</p>
<p>When tying a handle, the first argument to &quot;tie&quot; should begin with an asterisk. So, if you are tying STDOUT, use *STDOUT. If you have assigned it to a scalar variable, say $handle, use *$handle. &quot;tie $handle&quot; ties the scalar variable $handle, not the handle inside it.</p>
<p>In our example we're going to create a shouting handle.</p>

<pre>    package Shout;
</pre>
<dl> 
<dt>TIEHANDLE classname, LIST</dt> 
<dd>This is the constructor for the class. That means it is expected to return a blessed reference of some sort. The reference can be used to hold some internal information.  <pre>    sub TIEHANDLE { print &quot;&lt;shout&gt;\n&quot;; my $i; bless \$i, shift }
    </pre> </dd> 
<dt>WRITE this, LIST</dt> 
<dd>This method will be called when the handle is written to via the &quot;syswrite&quot; function.  <pre> sub WRITE {
     $r = shift;
     my($buf,$len,$offset) = @_;
     print &quot;WRITE called, \$buf=$buf, \$len=$len, \$offset=$offset&quot;;
 }
    </pre> </dd> 
<dt>PRINT this, LIST</dt> 
<dd>This method will be triggered every time the tied handle is printed to with the print() or say() functions. Beyond its self reference it also expects the list that was passed to the print function.  <pre>  sub PRINT { $r = shift; $$r++; print join($,,map(uc($_),@_)),$\ }
    </pre> <p>say() acts just like print() except $\ will be localized to &quot;\n&quot; so you need do nothing special to handle say() in PRINT().</p> </dd> 
<dt>PRINTF this, LIST</dt> 
<dd>This method will be triggered every time the tied handle is printed to with the printf() function. Beyond its self reference it also expects the format and list that was passed to the printf function.  <pre>    sub PRINTF {
        shift;
        my $fmt = shift;
        print sprintf($fmt, @_);
    }
    </pre> </dd> 
<dt>READ this, LIST</dt> 
<dd>This method will be called when the handle is read from via the &quot;read&quot; or &quot;sysread&quot; functions.  <pre> sub READ {
   my $self = shift;
   my $bufref = \$_[0];
   my(undef,$len,$offset) = @_;
   print &quot;READ called, \$buf=$bufref, \$len=$len, \$offset=$offset&quot;;
   # add to $$bufref, set $len to number of characters read
   $len;
 }
    </pre> </dd> 
<dt>READLINE this</dt> 
<dd>This method is called when the handle is read via &quot;&lt;HANDLE&gt;&quot; or &quot;readline HANDLE&quot;. <p>As per &quot;readline&quot;, in scalar context it should return the next line, or &quot;undef&quot; for no more data. In list context it should return all remaining lines, or an empty list for no more data. The strings returned should include the input record separator $/ (see perlvar), unless it is &quot;undef&quot; (which means &quot;slurp&quot; mode).</p>  <pre>    sub READLINE {
      my $r = shift;
      if (wantarray) {
        return (&quot;all remaining\n&quot;,
                &quot;lines up\n&quot;,
                &quot;to eof\n&quot;);
      } else {
        return &quot;READLINE called &quot; . ++$$r . &quot; times\n&quot;;
      }
    }
    </pre> </dd> 
<dt>GETC this</dt> 
<dd>This method will be called when the &quot;getc&quot; function is called.  <pre>    sub GETC { print &quot;Don't GETC, Get Perl&quot;; return &quot;a&quot;; }
    </pre> </dd> 
<dt>EOF this</dt> 
<dd>This method will be called when the &quot;eof&quot; function is called. <p>Starting with Perl 5.12, an additional integer parameter will be passed. It will be zero if &quot;eof&quot; is called without parameter; 1 if &quot;eof&quot; is given a filehandle as a parameter, e.g. eof(FH); and 2 in the very special case that the tied filehandle is &quot;ARGV&quot; and &quot;eof&quot; is called with an empty parameter list, e.g. eof().</p>  <pre>    sub EOF { not length $stringbuf }
    </pre> </dd> 
<dt>CLOSE this</dt> 
<dd>This method will be called when the handle is closed via the &quot;close&quot; function.  <pre>    sub CLOSE { print &quot;CLOSE called.\n&quot; }
    </pre> </dd> 
<dt>UNTIE this</dt> 
<dd>As with the other types of ties, this method will be called when &quot;untie&quot; happens. It may be appropriate to &quot;auto CLOSE&quot; when this occurs. See &quot;The &quot;untie&quot; Gotcha&quot; below.</dd> 
<dt>DESTROY this</dt> 
<dd>As with the other types of ties, this method will be called when the tied handle is about to be destroyed. This is useful for debugging and possibly cleaning up.  <pre>    sub DESTROY { print &quot;&lt;/shout&gt;\n&quot; }
    </pre> </dd>
</dl>
<p>Here's how to use our little example:</p>

<pre>    tie(*FOO,'Shout');
    print FOO &quot;hello\n&quot;;
    $x = 4; $y = 6;
    print FOO $x, &quot; plus &quot;, $y, &quot; equals &quot;, $x + $y, &quot;\n&quot;;
    print &lt;FOO&gt;;
</pre> <h3>UNTIE this</h3>
<p>You can define for all tie types an UNTIE method that will be called at <b>untie()</b>. See &quot;The &quot;untie&quot; Gotcha&quot; below.</p> <h3>The &quot;untie&quot; Gotcha</h3>
<p>If you intend making use of the object returned from either <b>tie()</b> or <b>tied()</b>, and if the tie's target class defines a destructor, there is a subtle gotcha you <i>must</i> guard against.</p>
<p>As setup, consider this (admittedly rather contrived) example of a tie; all it does is use a file to keep a log of the values assigned to a scalar.</p>

<pre>    package Remember;
    use v5.36;
    use IO::File;
    sub TIESCALAR {
        my $class = shift;
        my $filename = shift;
        my $handle = IO::File-&gt;new( &quot;&gt; $filename&quot; )
                         or die &quot;Cannot open $filename: $!\n&quot;;
        print $handle &quot;The Start\n&quot;;
        bless {FH =&gt; $handle, Value =&gt; 0}, $class;
    }
    sub FETCH {
        my $self = shift;
        return $self-&gt;{Value};
    }
    sub STORE {
        my $self = shift;
        my $value = shift;
        my $handle = $self-&gt;{FH};
        print $handle &quot;$value\n&quot;;
        $self-&gt;{Value} = $value;
    }
    sub DESTROY {
        my $self = shift;
        my $handle = $self-&gt;{FH};
        print $handle &quot;The End\n&quot;;
        close $handle;
    }
    1;
</pre>
<p>Here is an example that makes use of this tie:</p>

<pre>    use strict;
    use Remember;
    my $fred;
    tie $fred, 'Remember', 'myfile.txt';
    $fred = 1;
    $fred = 4;
    $fred = 5;
    untie $fred;
    system &quot;cat myfile.txt&quot;;
</pre>
<p>This is the output when it is executed:</p>

<pre>    The Start
    1
    4
    5
    The End
</pre>
<p>So far so good. Those of you who have been paying attention will have spotted that the tied object hasn't been used so far. So let's add an extra method to the Remember class to allow comments to be included in the file; say, something like this:</p>

<pre>    sub comment {
        my $self = shift;
        my $text = shift;
        my $handle = $self-&gt;{FH};
        print $handle $text, &quot;\n&quot;;
    }
</pre>
<p>And here is the previous example modified to use the &quot;comment&quot; method (which requires the tied object):</p>

<pre>    use strict;
    use Remember;
    my ($fred, $x);
    $x = tie $fred, 'Remember', 'myfile.txt';
    $fred = 1;
    $fred = 4;
    comment $x &quot;changing...&quot;;
    $fred = 5;
    untie $fred;
    system &quot;cat myfile.txt&quot;;
</pre>
<p>When this code is executed there is no output. Here's why:</p>
<p>When a variable is tied, it is associated with the object which is the return value of the TIESCALAR, TIEARRAY, or TIEHASH function. This object normally has only one reference, namely, the implicit reference from the tied variable. When <b>untie()</b> is called, that reference is destroyed. Then, as in the first example above, the object's destructor (DESTROY) is called, which is normal for objects that have no more valid references; and thus the file is closed.</p>
<p>In the second example, however, we have stored another reference to the tied object in $x. That means that when <b>untie()</b> gets called there will still be a valid reference to the object in existence, so the destructor is not called at that time, and thus the file is not closed. The reason there is no output is because the file buffers have not been flushed to disk.</p>
<p>Now that you know what the problem is, what can you do to avoid it? Prior to the introduction of the optional UNTIE method the only way was the good old &quot;-w&quot; flag. Which will spot any instances where you call <b>untie()</b> and there are still valid references to the tied object. If the second script above this near the top &quot;use warnings 'untie'&quot; or was run with the &quot;-w&quot; flag, Perl prints this warning message:</p>

<pre>    untie attempted while 1 inner references still exist
</pre>
<p>To get the script to work properly and silence the warning make sure there are no valid references to the tied object <i>before</i> <b>untie()</b> is called:</p>

<pre>    undef $x;
    untie $fred;
</pre>
<p>Now that UNTIE exists the class designer can decide which parts of the class functionality are really associated with &quot;untie&quot; and which with the object being destroyed. What makes sense for a given class depends on whether the inner references are being kept so that non-tie-related methods can be called on the object. But in most cases it probably makes sense to move the functionality that would have been in DESTROY to the UNTIE method.</p>
<p>If the UNTIE method exists then the warning above does not occur. Instead the UNTIE method is passed the count of &quot;extra&quot; references and can issue its own warning if appropriate. e.g. to replicate the no UNTIE case this method can be used:</p>

<pre> sub UNTIE
 {
  my ($obj,$count) = @_;
  carp &quot;untie attempted while $count inner references still exist&quot;
                                                              if $count;
 }
</pre> <h2>SEE ALSO</h2>
<p>See DB_File or Config for some interesting <b>tie()</b> implementations. A good starting point for many <b>tie()</b> implementations is with one of the modules Tie::Scalar, Tie::Array, Tie::Hash, or Tie::Handle.</p> <h2>BUGS</h2>
<p>The normal return provided by scalar(%hash) is not available. What this means is that using %tied_hash in boolean context doesn't work right (currently this always tests false, regardless of whether the hash is empty or hash elements). [ This paragraph needs review in light of changes in 5.25 ]</p>
<p>Localizing tied arrays or hashes does not work. After exiting the scope the arrays or the hashes are not restored.</p>
<p>Counting the number of entries in a hash via &quot;scalar(keys(%hash))&quot; or scalar(values(%hash)) is inefficient since it needs to iterate through all the entries with FIRSTKEY/NEXTKEY.</p>
<p>Tied hash/array slices cause multiple FETCH/STORE pairs, there are no tie methods for slice operations.</p>
<p>You cannot easily tie a multilevel data structure (such as a hash of hashes) to a dbm file. The first problem is that all but GDBM and Berkeley DB have size limitations, but beyond that, you also have problems with how references are to be represented on disk. One module that does attempt to address this need is DBM::Deep. Check your nearest CPAN site as described in perlmodlib for source code. Note that despite its name, DBM::Deep does not use dbm. Another earlier attempt at solving the problem is MLDBM, which is also available on the CPAN, but which has some fairly serious limitations.</p>
<p>Tied filehandles are still incomplete. <b>sysopen()</b>, <b>truncate()</b>, <b>flock()</b>, <b>fcntl()</b>, <b>stat()</b> and -X can't currently be trapped.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
<p>TIEHANDLE by Sven Verdoolaege &lt;<i>skimo@dns.ufsia.ac.be</i>&gt; and Doug MacEachern &lt;<i>dougm@osf.org</i>&gt;</p>
<p>UNTIE by Nick Ing-Simmons &lt;<i>nick@ing-simmons.net</i>&gt;</p>
<p>SCALAR by Tassilo von Parseval &lt;<i>tassilo.von.parseval@rwth-aachen.de</i>&gt;</p>
<p>Tying Arrays by Casey West &lt;<i>casey@geeknest.com</i>&gt;</p>
