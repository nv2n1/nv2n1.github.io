---
title: "Mail::Bulkmail::Object(3)"
name: "mail-bulkmail-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-bulkmail-object/"
description: "Mail::Bulkmail::Object – used to create subclasses for Mail::Bulkmail."
---

<p>Mail::Bulkmail::Object – used to create subclasses for Mail::Bulkmail.</p> <h2>AUTHOR</h2>
<p>Jim Thomason, jim@jimandkoka.com</p> <h2>DESCRIPTION</h2>
<p>Older versions of this code used to be contained within the Mail::Bulkmail package itself, but since 3.00 now has all of the code compartmentalized, I couldn't leave this in there. Well, technically I *could*, but I didn't like that. It's wasteful to make Mail::Bulkmail::Server a subclass of Mail::Bulkmail, for instance, since they don't share any methods, attributes, whatever. Well, none beyond the standard object methods that I like to use. Hence this module was born.</p>
<p>Of course, you don't have to use this to create subclasses, but you'll run the risk of making something with an inconsistent interface vs. the rest of the system. That'll confuse people and make them unhappy. So I recommend subclassing off of here to be consistent. Of course, you may not like these objects, but they do work well and are consistent. Consistency is very important in interface design, IMHO.</p> <h2>SET-UP</h2>
<p>You'll need to specify your conf files. There is the @conf_files array, toss in as many conf files as you'd like</p>

<pre> my @conf_files = qw(
        /etc/mail.bulkmail.cfg
        /etc/mail.bulkmail.cf2
 );
</pre>
<p>It'll just silently ignore any conf files that aren't present, so don't expect any errors. That's to allow you to place multiple conf files in for use on multiple servers and then not worry about them.</p>
<p>Multiple conf files are in significance order. So if mail.bulkmail.cfg and mail.bulkmail.cf2 both define a value for 'foo', then the one in mail.bulkmail.cfg is used. And so on, conf files listed earlier are more important. There is no way for a program to later look at a less significant conf value.</p> <h2>METHODS</h2>
<dl> 
<dt>conf_files</dt> 
<dd>conf_files returns your conf_files array.  <pre> my @conf_files = $class-&gt;conf_files();
    </pre> <p>You can also programmatically add a new conf_file this way.</p>  <pre> $class-&gt;conf_files('/path/to/new/conf.file', '/path/to/other/conf.file');      #, etc
    </pre> <p>However, it'd be better to specify your conf file at use time.</p>  <pre> use Mail::Bulkmail::Object 3.00 &quot;/path/to/conf.file&quot;;
    </pre> <p>This also (naturally) works in all subclasses.</p>  <pre> use Mail::Bulkmail 3.00 &quot;/path/to/conf.file&quot;;
 use Mail::Bulkmail::Dynamic 3.00 &quot;/path/to/conf/file&quot;;
    </pre> <p>and so on.</p> <p>Note that adding on via -&gt;conf_files or importing puts onto the FRONT of the @conf_files array, i.e., those conf files are more significant.</p> <p>So,</p>  <pre> @conf_files = qw(/path/to/file /path/to/file2);
 use Mail::Bulkmail::Object 3.00 &quot;/path/to/file3&quot; &quot;/path/to/file4&quot;;
 Mail::Bulkmail::Object-&gt;conf_files(&quot;/path/to/file5&quot;, &quot;/path/to/file6&quot;);
 print Mail::Bulkmail::Object-&gt;conf_files;
        #prints out /path/to/file5 /path/to/file6 /path/to/file3 /path/to/file4 /path/to/file path/to/file2
    </pre> <p>Note that you don't *need* conf files, you can still specify all information at construction time, or via mutators, or whatever. But a conf file can make your life a lot easier.</p> </dd> 
<dt>add_attr</dt> 
<dd>add_attr adds object attributes to the class. <p>Okay, now we're going to get into some philosophy. First of all, let me state that I *love* Perl's OO implementation. I usually get smacked upside the head when I say that, but I find it really easy to use, work with, manipulate, and so on. And there are things that you can do in Perl's OO that you can't in Java or C++ or the like. Perl, for example, can have *totally* private values that are completely inaccessible (lexicals, natch). private vars in the other languages can be redefined or tweaked or subclassed or otherwise gotten around in some form. Not Perl.</p> <p>And I obviously just adore Perl anyway. I get funny looks when I tell people that I like perl so much because it works the way I think. That bothers people for some reason.</p> <p>Anyway, as much as I like how it works, I don't like the fact that there's no consistent object type. An object is, of course, a blessed ((thingie)) (scalar, array, code, hash, etc) reference. And there are merits to using any of those things, depending upon the situation. Hashes are easy to work with and most similar to traditional objects.</p>  <pre> $object-&gt;{$attribute} = $value;
    </pre> <p>And whatnot. Arrays are much faster (typically 33% in tests I've done), but they suck to work with.</p>  <pre> $object-&gt;[15] = $value;        #the hell is '15'?
 (
  by the way, you can make this easier with variables defined to return the value, i.e.
  $object-&gt;[$attribute] = $value;       #assuming $attribute == 15
 )
    </pre> <p>Scalars are speciality and coderefs are left to the magicians. Don't get me wrong, coderefs as objects are nifty, but they can be tricky to work with.</p> <p>So, I wanted a consistent interface. I'm not going to claim credit for this idea, since I think I originally read it in Object Oriented Programming in Perl (Damien's book). In fact, I think the error reporting method I use was also originally detailed in there. Anyway, I liked it a lot and decided I'd implement my own version of it.</p> <p>Basically, attributes are accessed and mutated via methods.</p>  <pre> $object-&gt;attribute($value);
    </pre> <p>For all attributes. This way, the internal object can be whatever you'd like. I used to use mainly arrays for the speed boost, but lately I use hashes a lot because of the ease of dumping and reading the structure for debugging purposes. But, with this consistent interface of using methods to wrapper the attributes, I can change the implementation of the object (scalar, array, hash, code, whatever) up in this module and *nothing* else needs to change.</p> <p>Say you implemented a giant system in OO perl. And you chose hashrefs as your &quot;object&quot;. But then you needed a big speed boost later, which you could easily get by going to arrays. You'd have to go through your code and change all instances of $object-&gt;{$attribute} to $object-&gt;[15] or whatever. That's an awful lot of work.</p> <p>With everything wrappered up this way, changes can be made in the super object class and then automagically populate out everywhere with no code changes. Spiffy stuff.</p> <p>There are some disadvantages, there is a little more overhead for doing the additional method call, but it's usually negligible. And you can't do nice things like:</p>  <pre> $object-&gt;{$attribute}++;
 you'd have to do
 $object-&gt;attribute($object-&gt;attribute + 1);
    </pre> <p>Which is annoying. But I think it's offset by the consistent interface regardless of what your underlying object is.</p> <p>Enough with the philosophy, though. You need to know how this works.</p> <p>It's easy enough:</p>  <pre> package Some::Class;
 Some::Class-&gt;add_attr('foo');
    </pre> <p>Now your Some::Class objects have a foo attribute, which can be accessed as above. If called with a value, it's the mutator which sets the attribute to the new value and returns the new value. If called without one, it's the accessor which returns the value.</p>  <pre> my $obj = Some::Class-&gt;new();
 $obj-&gt;foo('bar');
 print $obj-&gt;foo();                     #prints bar
 print $obj-&gt;foo('boo');        #prints boo
 print $obj-&gt;foo();                     #prints boo
    </pre> <p>add_attr calls should only be in your module. <b>Never in your program</b>. And they really should be defined up at the top.</p> <p>Internally, an add_attr call creates a function inside your package of the name of the attribute which reflects through to the internal _accessor method which handles the mutating and accessing.</p> <p>There is another syntax for add_attr, to define a different internal accessor:</p>  <pre> Some::Class-&gt;add_attr(['foo', 'other_accessor']);
    </pre> <p>This creates method called 'foo' which talks to a separate accessor, in this case &quot;other_accessor&quot; instead of going to _accessor. This is useful if you want to create a validating method on your attribute.</p> <p>Additionally, it creates a normal method going to _accessor called '_foo', which is assumed to be the internal attribute slot your other accessor with use. In generall, for a given &quot;attribute&quot;, &quot;_attribute&quot; will be created for internal use.</p> <p>&quot;other_accessor&quot; will get the object as the first arg (as always) and the name of the internal method as the second.</p> <p>Example:</p>  <pre> Some::Class-&gt;add_attr(['foo', 'other_accessor']);
 $obj-&gt;foo('bee');
 sub other_accessor {
        my $self        = shift;
        my $method      = shift;        # &quot;_foo&quot;, in this example
        if (@_){
                my $val = shift;        # &quot;bee&quot;, in this example
                if ($val == 7){
                        return $self-&gt;$method($val);
                }
                else {
                        return $self-&gt;error(&quot;Cannot store value...foo must be 7!&quot;);
                };
        }
        else {
                return $self-&gt;$method();
        };
 };
    </pre> <p>And, finally, you can also pass in additional arguments as static args if desired.</p>  <pre> Some::Class-&gt;add_attr(['foo', 'other_accessor'], 'bar');
 $obj-&gt;foo('bee');
 sub other_accessor {
        my $self        = shift;
        my $method      = shift;
        my $static      = shift;        #'bar' in our example
        my $value       = shift;        #'bee' in our example
        .
        .
        .
 };
 All easy enough. Refer to any subclasses of this class for further examples.
    </pre> </dd> 
<dt>add_class_attr</dt> 
<dd>This is similar to add_attr, but instead of adding object attributes, it adds class attributes. You <b>cannot</b> have object and class attributes with the same name. This is by design. (error is a special case)  <pre> Some::Class-&gt;add_attr('foo');                  #object attribute foo
 Some::Class-&gt;add_class_attr('bar'):    #class attribute bar
 print $obj-&gt;foo();
 print Some::Class-&gt;bar();
    </pre> <p>Behaves the same as an object method added with add_attr, mutating with a value, accessing without one. Note that add_class_attr does not have the capability for additional internal methods or static values. If you want those on a class method, you'll have to wrapper the class attribute yourself on a per case basis.</p> <p>Note that you can access class attributes via an object (as expected), but it's frowned upon since it may be confusing.</p> <p>class attributes are automatically initialized to any values in the conf file upon adding, if present.</p> </dd> 
<dt>add_tricke_class_attr</dt> 
<dd>It's things like this why I really love Perl. <p>add_trickle_class_attr behaves the same as add_class_attr with the addition that it will trickle the attribute down into any class as it is called. This is useful for subclasses.</p> <p>Watch:</p>  <pre> package SuperClass;
 SuperClass-&gt;add_class_attr('foo');
 SuperClass-&gt;foo('bar');
 package SubClass;
 @ISA = qw(SuperClass);
 print SubClass-&gt;foo();                 #prints bar
 print SuperClass-&gt;foo();               #prints bar
 print SuperClass-&gt;foo('baz');  #prints baz
 print SubClass-&gt;foo();                 #prints baz
 print SubClass-&gt;foo('dee');    #prints dee
 print SuperClass-&gt;foo();               #prints dee
    </pre> <p>See? The attribute is still stored in the super class, so changing it in a subclass changes it in the super class as well. Usually, this behavior is fine, but sometimes you don't want that to happen. That's where add_trickle_class_attr comes in. Its first call will snag the value from the SuperClass, but then it will have its own attribute that's separate.</p> <p>Again, watch:</p>  <pre> package SuperClass;
 SuperClass-&gt;add_trickle_class_attr('foo');
 SuperClass-&gt;foo('bar');
 package SubClass;
 @ISA = qw(SuperClass);
 print SubClass-&gt;foo();                 #prints bar
 print SuperClass-&gt;foo();               #prints bar
 print SuperClass-&gt;foo('baz');  #prints baz
 print SubClass-&gt;foo();                 #prints bar
 print SubClass-&gt;foo('dee');    #prints dee
 print SuperClass-&gt;foo();               #prints baz
    </pre> <p>This is useful if you have an attribute that should be unique to a class and all subclasses. These are equivalent:</p>  <pre> package SuperClass;
 SuperClass-&gt;add_class_attr('foo');
 package SubClass
 SubClass-&gt;add_class_attr('foo');
 and
 package SuperClass;
 SuperClass-&gt;add_trickle_class_attr('foo');
    </pre> <p>You'll usually just use add_class_attr. Only use trickle_class_attr if you know you need to, since you rarely would. There is a *slight* bit of additional processing required for trickled accessors.</p> <p>trickled class attributes are automatically initialized to any values in the conf file upon adding, if present.</p> </dd> 
<dt>error and errcode</dt> 
<dd>error rocks. All error reporting is set and relayed through error. It's a standard accessor, and an *almost* standard mutator. The difference is that when used as a mutator, it returns undef (or an empty list) instead of the value mutated to. <p>If a method fails, it is expected to return undef (or an empty list) and set error.</p> <p>example:</p>  <pre> sub someMethod {
        my $self = shift;
        my $value = shift;
        if ($value &gt; 10){
                return 1;               #success
        }
        else {
                return $self-&gt;error(&quot;Values must be greater than 10&quot;);
        };
 };
 $object-&gt;someMethod(15) || die $object-&gt;error; #succeeds
 $object-&gt;someMethod(5)  || die $object-&gt;error; #dies with an error...&quot;Values must be greater than 10&quot;
    </pre> <p>Be warned if your method can return '0', this is a valid successful return and shouldn't give an error. But most of the time, you're fine with &quot;true is success, false is failure&quot;</p> <p>As you can see in the example, we mutate the error attribute to the value passed, but it returns undef.</p> <p>However, error messages can change and can be difficult to parse. So we also have an error code, accessed by errcode. This is expected to be consistent and machine parseable. It is mutated by the second argument to -&gt;error</p> <p>example:</p>  <pre> sub someMethod {
        my $self = shift;
        my $value = shift;
        if ($value &gt; 10){
                return 1;               #success
        }
        else {
                return $self-&gt;error(&quot;Values must be greater than 10&quot;, &quot;ERR77&quot;);
        };
 };
 $object-&gt;someMethod(15) || die $object-&gt;error;         #succeeds
 $object-&gt;someMethod(5)  || die $object-&gt;errcode;       #dies with an error code ... &quot;ERR77&quot;
    </pre> <p>If your code is looking for an error, read the errcode. if a human is looking at it, display the error. Easy as pie.</p> <p>Both classes and objects have error methods.</p>  <pre> my $obj = Some::Class-&gt;new() || die Some::Class-&gt;error();
 $obj-&gt;foo() || die $obj-&gt;error();
    </pre> <p>Note that error is a special method, and not just a normal accessor or class attribute. As such:</p>  <pre> my $obj = Some::Class-&gt;new();
 Some::Class-&gt;error('foo');
 print $obj-&gt;error();                   #prints undef
 print Some::Class-&gt;error();    #prints foo
    </pre> <p>i.e., you will <b>not</b> get a class error message by calling -&gt;error on an object.</p> <p>There is also an optional third paramenter...&quot;not logged&quot;, which sounds horribly ugly, I know. But it is a bit of an after-market hack, so it's to be expected. The third argument does what you'd think, it prevents the error message from being logged.</p>  <pre> $self-&gt;error(&quot;This is an error message&quot;, &quot;code&quot;, &quot;not logged&quot;);
    </pre> <p>Any true value may be passed for the 3rd argument, but something that makes it obvious what it's doing is recommended, hence my use of 'not logged'. This is useful for bubbling up errors.</p>  <pre> $class-&gt;error($self-&gt;error, $self-&gt;errcode, 'not logged');
    </pre> <p>The reason is that the error was already logged when it was stored in $self. So you'd end up logging it twice in your error file, which is very confusing. So it's recommended to use the three argument form for errors that are bubbling up, but not elsewhere.</p> <p>As of 3.06, if an error is returned in a list context, an empty list will be returned instead of undef. undef is still returned in a scalar context.</p> </dd> 
<dt>errcode</dt> 
<dd>errcode is an accessor ONLY. You can only mutate the errcode via error, see above.  <pre> print $obj-&gt;errcode;
    </pre> <p>Both objects and classes have errcode methods.</p>  <pre> my $obj = Some::Class-&gt;new() || die Some::Class-&gt;errcode();
 $obj-&gt;foo() || die $obj-&gt;errcode();
    </pre> <p>Where possible, the pod will note errors that a method is known to be able to return. Please note that this will <b>never</b> be an all inclusive list of all error codes that may possibly ever be returned by this method. Only error codes generated by a particular method will be listed.</p> </dd> 
<dt>errstring</dt> 
<dd>errstring is just a quick alias for:  <pre> $bulk-&gt;error . &quot;: &quot; . $bulk-&gt;errcode;
    </pre> <p>Nothing more.</p> </dd> 
<dt>errvals</dt> 
<dd>similar to errstring, but returns the error and errcode in an array. This is great for bubbling up error messages.  <pre> $attribute = $obj-&gt;foo() || return $self-&gt;error($obj-&gt;errvals);
    </pre> </dd> 
<dt>read_conf_file</dt> 
<dd>read_conf_file will read in the conf files specified in the @conf_files array up at the top. <p>You can also pass in a list of conf files to read, in most to least significant order, same as the @conf_files array.</p>  <pre> my $conf = Mail::Bulkmail::Object-&gt;read_conf_file();
 or
 my $conf = Mail::Bulkmail::Object-&gt;read_conf_file('/other/conf.file');
    </pre> <p>If you pass in a list of conf files, then the internal @conf_files array is bypassed.</p> <p>$conf is a hashref of hashrefs. the main keys are the package names, the values are the hashes of the values for that object.</p> <p>Example:</p>  <pre> #conf file
 define package Mail::Bulkmail
 use_envelope = 1
 Trusting @= duplicates
 define package Mail::Bulkmail::Server
 Smtp = your.smtp.com
 Port = 25
 $conf = {
        'Mail::Bulkmail' =&gt; {
                'use_envelope' =&gt; 1,
                'Trusting' =&gt; ['duplicates']
        },
        'Mail::Bulkmail::Server' =&gt; {
                'Smtp' =&gt; 'your.smtp.com',
                'Port' =&gt; 25
        }
 };
    </pre> <p>read_conf_file is called at object initialization. Any defaults for your object are read in at this time. You'll rarely need to read the conf file yourself, since at object creation it is read and parsed and the values passed on.</p> <p><b>Be sure to read up on the conf file structure, below</b></p> <p>The conf file is only re-read if it has been modified since the last time it was read.</p> <p>this method is known to be able to return MBO002 - Invalid conf file</p> </dd> 
<dt>gen_handle</dt> 
<dd>returns a filehandle in a different package. Useful for when you need to open filehandles and pass 'em around.  <pre> my $handle = Mail::Bulkmail-&gt;gen_handle();
 open ($handle, &quot;/path/to/my/list&quot;);
 my $bulk = Mail::Bulkmail-&gt;new(
        'LIST' =&gt; $handle
 );
    </pre> <p>You never need to use gen_handle if you don't want to. It's used extensively internally, though.</p> </dd> 
<dt>new</dt> 
<dd>Finally! The <b>constructor</b>. It's very easy, for a minimalist object, do this:  <pre> my $obj = Class-&gt;new() || die Class-&gt;error();
    </pre> <p>Ta da! You have an object. Any attributes specified in the conf file will be loaded into your object. So if your conf file defines 'foo' as 'bar', then $obj-&gt;foo will now equal 'bar'.</p> <p>If you'd like, you can also pass in method/value pairs to the constructor.</p>  <pre> my $obj = Class-&gt;new(
        'attribute' =&gt; '17',
        'foo'           =&gt; 'baz',
        'method'        =&gt; '88'
 ) || die Class-&gt;error();
    </pre> <p>This is (roughly) the same as:</p>  <pre> my $obj = Class-&gt;new() || die Class-&gt;error();
 $obj-&gt;attribute(17) || die $obj-&gt;error();
 $obj-&gt;foo('baz') || die $obj-&gt;error();
 $obj-&gt;method(88) || die $obj-&gt;error();
    </pre> <p>Any accessors or methods you'd like may be passed to the constructor. Any unknown pairs will be silently ignored. If you pass a method/value pair to the constructor, it will override any equivalent method/value pair in the conf file.</p> <p>Additionally, if you need to set up values in your object, this is the place to do it. Note that setting default values should probably be done in the conf file, but if you need to populate a data structure into a method, do it here.</p>  <pre> package SubClass;
 @ISA = qw(SuperClass);
 sub new {
        return shift-&gt;new(
                'servers'               =&gt; [],
                'connections'   =&gt; {},
                @_
        );
 };
    </pre> <p>This will cause your SubClass to use the normal constructor, but get default values of the empty data structures specified.</p> </dd> 
<dt>init</dt> 
<dd>The object initializer. Arguably more important than the constructor, but not something you need to worry about. The constructor calls it internally, and you really shouldn't touch it or override it. But I wanted it here so you know what it does. <p>Simply, it iterates through the conf file and mutates any of your object attributes to the value specified in the conf file. It then iterates through the hash you passed to -&gt;<b>new()</b> and does the same thing, overriding any conf values, if necessary.</p> <p>init is smart enough to use all super class values defined in the conf file, in hierarchy order. So if your conf file contains:</p>  <pre> define package SuperClass
 foo = 'bar'
    </pre> <p>And you're creating a new SubClass object, then it will get the default of foo = 'bar' as in the conf file, despite the fact that it was not defined for your own package. Naturally, the more significant definition is used.</p>  <pre> define package SuperClass
 foo = 'bar'
 define package SubClass
 foo = 'baz'
    </pre> <p>SuperClass objects will default foo to 'bar', SubClass objects will default foo to 'baz'</p> <p>this method is known to be able to return</p>  <pre> MBO003 - could not initialize value to conf value
 MBO004 - could not initialize value to constructor value
 MBO006 - odd number of elements in hash assignment
    </pre> </dd> 
<dt>isa_path</dt> 
<dd>This is mainly used by the conf reader, but I wanted to make it publicly accessible. Given a class, it will return an arrayref containing all of the superclasses of that class, in inheritance order. <p>Note that once a path is looked up for a class, it is cached. So if you dynamically change @ISA, it won't be reflected in the return of isa_path. Obviously, dynamically changing @ISA is frowned upon as a result.</p> </dd> 
<dt>getNextLine</dt> 
<dd>getNextLine is called on either a filehandleref, an arrayref, or a coderef  <pre> $obj-&gt;getNextLine(\*FOO);
    </pre> <p>will return the next line off of FOO;</p>  <pre> $obj-&gt;getNextLine(\@foo);
    </pre> <p>will shift the next line off of @foo and return it.</p>  <pre> $obj-&gt;getNextLine(\&amp;foo);
    </pre> <p>will call foo($obj) and return whatever the function returns.</p> <p>Note that your bulkmail object is the first argument passed to your function. It's not called as a method, but the object is still the first argument passed.</p> <p>This is mainly used with attribues going through _file_accessor.</p>  <pre> package SomeClass;
 SomeClass-&gt;add_attr(['FOO', '_file_accessor'], &quot;&lt;&quot;);
 my $obj = SomeClass-&gt;new(
        FOO =&gt; \&amp;foo
 ) || die SomeClass-&gt;error();
 my $val = $obj-&gt;getNextLine($obj-&gt;FOO);
    </pre> </dd> 
<dt>logToFile</dt> 
<dd>logToFile is the opposite of getNextLine, it writes out a value instead of reading it. <p>logToFile is called on either a filehandleref, an arrayref, or a coderef</p>  <pre> $obj-&gt;logToFile(\*FOO, &quot;bar&quot;);
    </pre> <p>will append a new line to FOO, &quot;bar&quot;</p>  <pre> $obj-&gt;logToFile(\@foo, &quot;bar&quot;);
    </pre> <p>will push the value &quot;bar&quot; onto the end of @foo</p>  <pre> $obj-&gt;logToFile(\&amp;foo, &quot;bar&quot;);
    </pre> <p>will call foo($obj, &quot;bar&quot;)</p> <p>Note that your bulkmail object is the first argument passed to your function. It's not called as a method, but the object is still the first argument passed.</p> <p>This is mainly used with attribues going through _file_accessor.</p>  <pre> package SomeClass;
 SomeClass-&gt;add_attr(['FOO', '_file_accessor'], &quot;&gt;&gt;&quot;);
 my $obj = SomeClass-&gt;new(
        FOO =&gt; \&amp;foo
 ) || die SomeClass-&gt;error();
 my $val = $obj-&gt;logToFile($obj-&gt;FOO, &quot;valid address);
    </pre> <p>Internally, logToFile calls convert_to_scalar on the value it is called with.</p> <p>This method is known to be able to return:</p>  <pre> MBO005 - cannot log to file
    </pre> </dd> 
<dt>convert_to_scalar</dt> 
<dd>called by logToFile. used to convert the value passed to a scalar. <p>Mail::Bulkmail::Object's convert_to_scalar method will only handle scalars, it will dereference scalarrefs, or return scalar values. This method will also strip out any carriage returns or newlines within the scalar before returning it. If passed by reference, your original variable will not be modified.</p> <p>This is useful to subclass if you ever want to log values other than simple scalars</p> </dd> 
<dt>ERRFILE</dt> 
<dd>This is an optional log file to keep track of any errors that occur. <p>ERRFILE may be either a coderef, globref, arrayref, or string literal.</p> <p>If a string literal, then Mail::Bulkmail::Object will attempt to open that file (in append mode) as your log:</p>  <pre> $bulk-&gt;ERRFILE(&quot;/path/to/my/error.file&quot;);
    </pre> <p>If a globref, it is assumed to be an open filehandle in append mode:</p>  <pre> open (E, &quot;&gt;&gt;/path/to/my/error.file&quot;);
 $bulk-&gt;ERRFILE(\*E);
    </pre> <p>if a coderef, it is assumed to be a function to call with the address as an argument:</p>  <pre> sub E { print &quot;ERROR : &quot;, shift, &quot;\n&quot;};        #or whatever your code is
 $bulk-&gt;ERRFILE(\&amp;E);
    </pre> <p>if an arrayref, then bad addresses will be pushed on to the end of it</p>  <pre> $bulk-&gt;ERRFILE(\@errors);
    </pre> <p>Use whichever item is most convenient, and Mail::Bulkmail::Object will take it from there.</p> <p>It is recommended you turn on ERRFILE in a debugging envrionment, and leave it off in production. You probably shouldn't be getting errors in a production environment, but there may be internal errors that you're not even aware of, so you'll end up filling up that file. And there's the slight additional overhead.</p> <p>Keep it on in production if you know what you're doing, off otherwise.</p> </dd>
</dl> <h2>CONF FILE specification</h2>
<p>Your conf files are very important. You did specify them up in the @conf_files list above, right? Of course you did.</p>
<p>But now you need to know how they look. They're pretty easy.</p>
<p>Each line of the conf file is a name = value pair.</p>

<pre> ERRFILE = /path/to/err.file
</pre>
<p>Do not put the value in quotes, or they will be assigned.</p>

<pre> ERRFILE = /path/to/err.file            #ERRFILE is /path/to/err.file
 ERRFILE = &quot;/path/to/err.file&quot;          #ERRFILE is &quot;/path/to/err.file&quot;
</pre>
<p>the conf file is analyzed by the object initializer, and then each value is passed to the appropriate object upon object creation. So, in this case your ERRFILE class_attribute would be set to ERRFILE leading and trailing whitespace is stripped.</p>

<pre> so these are all the same:
 ERRFILE = /path/to/err.file
    ERRFILE        =     /path/to/err.file
            ERRFILE =        /path/to/err.file
                                                                                        ^^^^^extra spaces
</pre>
<p>Your conf file is read by read_conf_file. As you saw in the docs for read_conf_file, it creates a hashref. The top hashref has keys of package names, and the conf-&gt;{package} hashref is the name value pairs. To do that, you'll need to define which package you're looking at.</p>

<pre> define package SomeClass
 define package OtherClass
 ERRFILE = /path/to/err.file
</pre>
<p>So ERRFILE is now defined for OtherClass, but not for SomeClass (unless of course, OtherClass is a sub-class of SomeClass)</p>
<p>If you do not define a package, then the default package is assumed.</p>
<p>Multiple entries in a conf file take the last one.</p>

<pre> define package SomeClass
 ERRFILE = /path/to/err.file
 ERRFILE = /path/to/err.other.file
</pre>
<p>so SomeClass-&gt;ERRFILE is /path/to/err.other.file There is no way to programmatically access /path/to/err.file, the value was destroyed, even though it is still in the conf file.</p>
<p>There is one magic value token...undef</p>

<pre> ERRFILE = undef
</pre>
<p>This will set ERRFILE to the perl value 'undef', as opposed to the literal string &quot;undef&quot;</p>
<p>Sometimes, you will want to give a conf entry multiple values. Then, use the @= syntax.</p>

<pre> define package SomeClass
 foo = 7
 bar @= 8
 bar @= 9
</pre>
<p>SomeClass-&gt;foo will be 7, SomeClass-&gt;bar will be [8, 9]</p>
<p>There is no way to assign a value more complex than a scalar or an arrayref.</p>
<p>Comments are lines that begin with a #</p>

<pre> #enter the SomeClass package
 define package SomeClass
 #connections stores the maximum number of connections we want
 connections = 7
</pre>
<p>If you want to get *really* fancy, you can restrict values to the user that is running the script. Use the :ID syntax for that.</p>

<pre> define package SomeClass
 #everyone else gets this value
 foo = 11
 #user 87 gets this value
 87:foo = 9
 #user 93 gets this value
 93:foo = 10
</pre>
<p>Note that a default value must be listed FIRST, or it will override any user specific values.</p> <h2>SAMPLE CONF FILE</h2>
<pre> #this is in the default package
 ERRFILE = /path/to/err.file
 define package Mail::Bulkmail::Server
 #set our Smtp Server
 Smtp   = your.smtp.cpm
 #set our Port
 Port   = 25
 define package JIM::SubClass
 #store the IDs of the server objects we want to use by default
 servers @= 7
 servers @= 19
 servers @= 34
</pre> <h2>GRAMMAR</h2>
<p>In fact, we'll even get fancy, and specify an ABNF grammar for the conf file.</p>

<pre>        CONFFILE = *(LINE &quot;\n&quot;)                                 ; a conf file consists of 0 or more lines
        LINE = (
                        DEFINE                  ; definition line
                        / COMMENT               ; comment line
                        / EQUATION              ; equation line
                        / *(WSP)                ; blank line
                ) &quot;\n&quot;                          ; followed by a newline character
        DEFINE = %b100 %b101 %b102 %b105 %b110 %b101 %b32 %b112 %b97 %b99 %b107 %b97 %b103 %b101 TEXT
                ; the literal string &quot;define package&quot; in lower case, followed by TEXT
        COMMENT = *(WSP) &quot;#&quot; TEXT
        EQUATION = *(WSP) (VARIABLE / USER_VARIABLE) *(WSP) EQUATION_SYMBOL *(WSP) VALUE *(WSP)
        USER_VARIABLE = USER *(WSP) &quot;:&quot; *(WSP) VARIABLE
        USER = 1*(DIGIT)
        EQUATION_SYMBOL = &quot;=&quot; / &quot;@=&quot;
        VALUE = *(TEXT)
        USER_VARIABLE = *(TEXT)
        TEXT = VISIBLE *(VISIBLE / WSP) [VISIBLE]
        VISIBLE = %d33-%d126    ; visible ascii characters
</pre> <h2>SEE ALSO</h2>
<p>Mail::Bulkmail, Mail::Bulkmail::Server</p> <h2>COPYRIGHT (again)</h2>
<p>Copyright and (c) 1999, 2000, 2001, 2002, 2003 James A Thomason III (jim@jimandkoka.com). All rights reserved. Mail::Bulkmail::Object is distributed under the terms of the Perl Artistic License.</p> <h2>CONTACT INFO</h2>
<p>So you don't have to scroll all the way back to the top, I'm Jim Thomason (jim@jimandkoka.com) and feedback is appreciated. Bug reports/suggestions/questions/etc. Hell, drop me a line to let me know that you're using the module and that it's made your life easier. :-)</p>
