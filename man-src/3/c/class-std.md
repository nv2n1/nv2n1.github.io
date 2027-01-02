---
title: "Class::Std(3)"
name: "class-std"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-std/"
description: "Class::Std – Support for creating standard \"inside-out\" classes"
---

<p>Class::Std – Support for creating standard &quot;inside-out&quot; classes</p> <h2>VERSION</h2>
<p>This document describes Class::Std version 0.013</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Class::Std;
    # Create storage for object attributes...
    my %name : ATTR;
    my %rank : ATTR;
    my %snum : ATTR;
    my %public_data : ATTR;
    # Handle initialization of objects of this class...
    sub BUILD {
        my ($self, $obj_ID, $arg_ref) = @_;
        $name{$obj_ID} = check_name( $arg_ref-&gt;{name} );
        $rank{$obj_ID} = check_rank( $arg_ref-&gt;{rank} );
        $snum{$obj_ID} = _gen_uniq_serial_num();
    }
    # Handle cleanup of objects of this class...
    sub DEMOLISH {
        my ($self, $obj_ID) = @_;
        _recycle_serial_num( $snum{$obj_ID} );
    }
    # Handle unknown method calls...
    sub AUTOMETHOD {
        my ($self, $obj_ID, @other_args) = @_;
        # Return any public data...
        if ( m/\A get_(.*)/ ) {  # Method name passed in $_
            my $get_what = $1;
            return sub {
                return $public_data{$obj_ID}{$get_what};
            }
        }
        warn "Can't call $method_name on ", ref $self, " object";
        return;   # The call is declined by not returning a sub ref
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides tools that help to implement the &quot;inside out object&quot; class structure in a convenient and standard way.</p>
<p><i>Portions of the following code and documentation from &quot;Perl Best Practices&quot;</i> <i>copyright (c) 2005 by O'Reilly Media, Inc. and reprinted with permission.</i></p> <h3>Introduction</h3>
<p>Most programmers who use Perl's object-oriented features construct their objects by blessing a hash. But, in doing so, they undermine the robustness of the OO approach. Hash-based objects are unencapsulated: their entries are open for the world to access and modify.</p>
<p>Objects without effective encapsulation are vulnerable. Instead of politely respecting their public interface, some clever client coder inevitably will realize that it's marginally faster to interact directly with the underlying implementation, pulling out attribute values directly from the hash of an object:</p>

<pre>    for my $file ( get_file_objs() ) {
        print $file-&gt;{name}, &quot;\n&quot;;
    }
</pre>
<p>instead of using the official interface:</p>

<pre>    for my $file ( get_file_objs() ) {
        print $file-&gt;get_name(), &quot;\n&quot;;
    }
</pre>
<p>From the moment someone does that, your class is no longer cleanly decoupled from the code that uses it. You can't be sure that any bugs in your class are actually caused by the internals of your class, and not the result of some kind of monkeying by the client code. And to make matters worse, now you can't ever change those internals without the risk of breaking some other part of the system.</p>
<p>There is a simple, convenient, and utterly secure way to prevent client code from accessing the internals of the objects you provide. Happily, that approach also guards against misspelling attribute names (a common error in hash-based classes), as well as being just as fast as--and often more memory-efficient than--ordinary hash-based objects.</p>
<p>That approach is referred to by various names--flyweight scalars, warehoused attributes, inverted indices--but most commonly it's known as: inside-out objects. Consider the following class definitions:</p>

<pre>    package File::Hierarchy;
    {
        # Objects of this class have the following attributes...
        my %root_of;   # The root directory of the file hierarchy
        my %files_of;  # Array storing object for each file in root directory
        
        # Constructor takes path of file system root directory...
        sub new {
            my ($class, $root) = @_;
        
            # Bless a scalar to instantiate the new object...
            my $new_object = bless \do{my $anon_scalar}, $class;
        
            # Initialize the object's &quot;root&quot; attribute...
            $root_of{ident $new_object} = $root;
        
            return $new_object;
        }
        
        # Retrieve files from root directory...
        sub get_files {
            my ($self) = @_;
        
            # Load up the &quot;files&quot; attribute, if necessary...
            if (!exists $files_of{ident $self}) {
                $files_of{ident $self} 
                    = File::System-&gt;list_files($root_of{ident $self});
            }
        
            # Flatten the &quot;files&quot; attribute's array to produce a file list...
            return @{ $files_of{ident $self} };
        }
    }
    package File::Hierarchy::File;
    {    
        # Objects of this class have the following attributes...
        my %name_of;  # the name of the file
        
        # Constructor takes name of file...
        sub new {
            my ($class, $filename) = @_;
        
            # Bless a scalar to instantiate the new object...
            my $new_object = bless \do{my $anon_scalar}, $class;
        
            # Initialize the object's &quot;name&quot; attribute...
            $name_of{ident $new_object} = $filename;
        
            return $new_object;
        }
        
        # Retrieve name of file...
        sub get_name {
            my ($self) = @_;
        
            return $name_of{ident $self};
        }
    }
</pre>
<p>Unlike a hash-based class, each of these inside-out class is specified inside a surrounding code block:</p>

<pre>    package File::Hierarchy;
    {
        # [Class specification here]
    }
    package File::Hierarchy::File;
    {
        # [Class specification here]
    }
</pre>
<p>That block is vital, because it creates a limited scope, to which any lexical variables that are declared as part of the class will automatically be restricted.</p>
<p>The next difference between the two versions of the classes is that each attribute of <i>all</i> the objects in the class is now stored in a separate single hash:</p>

<pre>    # Objects of this class have the following attributes...
    my %root_of;   # The root directory of the file hierarchy
    my %files_of;  # Array storing object for each file in root directory
</pre>
<p>This is 90 degrees to the usual hash-based approach. In hash-based classes, all the attributes of one object are stored in a single hash; in inside-out classes, one attribute from all objects is stored in a single hash. Diagrammatically:</p>

<pre>    Hash-based:
                     Attribute 1      Attribute 2
     Object A    { attr1 =&gt; $valA1,  attr2 =&gt; $val2 }
     Object B    { attr1 =&gt; $valB1,  attr2 =&gt; $val2 }
     Object C    { attr1 =&gt; $valB1,  attr2 =&gt; $val2 }
    Inside-out:
                      Object A           Object B          Object C
    Attribute 1  { 19817 =&gt; $valA1,  172616 =&gt; $valB1,  67142 =&gt; $valC1 }
    Attribute 2  { 19817 =&gt; $valA2,  172616 =&gt; $valB2,  67142 =&gt; $valC3 }
    Attribute 3  { 19817 =&gt; $valA3,  172616 =&gt; $valB3,  67142 =&gt; $valC3 }
</pre>
<p>So the attributes belonging to each object are distributed across a set of predeclared hashes, rather than being squashed together into one anonymous hash.</p>
<p>This is a significant improvement. By telling Perl what attributes you expect to use, you enable the compiler to check--via use strict--that you do indeed use only those attributes.</p>
<p>That's because of the third difference in the two approaches. Each attribute of a hash-based object is stored in an entry in the object's hash: &quot;$self-&gt;{name}&quot;. In other words, the name of a hash-based attribute is symbolic: specified by the string value of a hash key. In contrast, each attribute of an inside-out object is stored in an entry of the attribute's hash: $name_of{ident $self}. So the name of an inside-out attribute isn't symbolic; it's a hard-coded variable name.</p>
<p>With hash-based objects, if an attribute name is accidentally misspelled in some method:</p>

<pre>    sub set_name {
        my ($self, $new_name) = @_;
        $self-&gt;{naem} = $new_name;             # Oops!
        return;
    }
</pre>
<p>then the $self hash will obligingly--and silently!--create a new entry in the hash, with the key 'naem', then assign the new name to it. But since every other method in the class correctly refers to the attribute as &quot;$self-&quot;{name}&gt;, assigning the new value to &quot;$self-&quot;{naem}&gt; effectively makes that assigned value &quot;vanish&quot;.</p>
<p>With inside-out objects, however, an object's &quot;name&quot; attribute is stored as an entry in the class's lexical %name_of hash. If the attribute name is misspelled then you're attempting to refer to an entirely different hash: %naem_of. Like so:</p>

<pre>    sub set_name {
        my ($self, $new_name) = @_;
        $naem_of{ident $self} = $new_name;     # Kaboom!
        return;
    }
</pre>
<p>But, since there's no such hash declared in the scope, use strict will complain (with extreme prejudice):</p>

<pre>    Global symbol &quot;%naem_of&quot; requires explicit package name at Hierarchy.pm line 86
</pre>
<p>Not only is that consistency check now automatic, it's also performed at compile time.</p>
<p>The next difference is even more important and beneficial. Instead of blessing an empty anonymous hash as the new object:</p>

<pre>    my $new_object = bless {}, $class;
</pre>
<p>the inside-out constructor blesses an empty anonymous scalar:</p>

<pre>    my $new_object = bless \do{my $anon_scalar}, $class;
</pre>
<p>That odd-looking &quot;\do{my $anon_scalar}&quot; construct is needed because there's no built-in syntax in Perl for creating a reference to an anonymous scalar; you have to roll-your-own.</p>
<p>The anonymous scalar is immediately passed to bless, which anoints it as an object of the appropriate class. The resulting object reference is then stored in $new_object.</p>
<p>Once the object exists, it's used to create a unique key (&quot;ident $new_object&quot;) under which each attribute that belongs to the object will be stored (e.g. $root_of{ident $new_object} or $name_of{ident $self}). The &quot;ident()&quot; utility that produces this unique key is provided by the Class::Std module and is identical in effect to the &quot;refaddr()&quot; function in the standard Scalar::Util module.</p>
<p>To recap: every inside-out object is a blessed scalar, and has--intrinsic to it--a unique identifying integer. That integer can be obtained from the object reference itself, and then used to access a unique entry for the object in each of the class's attribute hashes.</p>
<p>This means that every inside-out object is nothing more than an unintialized scalar. When your constructor passes a new inside-out object back to the client code, all that comes back is an empty scalar, which makes it impossible for that client code to gain direct access to the object's internal state.</p>
<p>Of the several popular methods of reliably enforcing encapsulation in Perl, inside-out objects are also by far the cheapest. The run-time performance of inside-out classes is effectively identical to that of regular hash-based classes. In particular, in both schemes, every attribute access requires only a single hash look-up. The only appreciable difference in speed occurs when an inside-out object is destroyed.</p>
<p>Hash-based classes usually don't even have destructors. When the object's reference count decrements to zero, the hash is automatically reclaimed, and any data structures stored inside the hash are likewise cleaned up. This works so well that many OO Perl programmers find they never need to write a &quot;DESTROY()&quot; method; Perl's built-in garbage collection handles everything just fine. In fact, the only time a destructor is needed is when objects have to manage resources outside that are not actually located inside the object, resources that need to be separately deallocated.</p>
<p>But the whole point of an inside-out object is that its attributes are stored in allocated hashes that are not actually located inside the object. That's precisely how it achieves secure encapsulation: by not sending the attributes out into the client code.</p>
<p>Unfortunately, that means when an inside-out object is eventually garbage collected, the only storage that is reclaimed is the single blessed scalar implementing the object. The object's attributes are entirely unaffected by the object's deallocation, because the attributes are not inside the object, nor are they referred to by it in any way.</p>
<p>Instead, the attributes are referred to by the various attribute hashes in which they're stored. And since those hashes will continue to exist until the end of the program, the defunct object's orphaned attributes will likewise continue to exist, safely nestled inside their respective hashes, but now untended by any object. In other words, when an inside- out object dies, its associated attribute hashes leak memory.</p>
<p>The solution is simple. Every inside-out class has to provide a destructor that &quot;manually&quot; cleans up the attributes of the object being destructed:</p>

<pre>    package File::Hierarchy;
    {
        # Objects of this class have the following attributes...
        my %root_of;   # The root directory of the file hierarchy
        my %files_of;  # Array storing object for each file in root directory
        
        # Constructor takes path of file system root directory...
        sub new {
            # As before
        }
        
        # Retrieve files from root directory...
        sub get_files {
            # As before
        }
        # Clean up attributes when object is destroyed...
        sub DESTROY {
            my ($self) = @_;
            delete $root_of{ident $self};
            delete $files_of{ident $self};
        }
    }
</pre>
<p>The obligation to provide a destructor like this in every inside-out class can be mildly irritating, but it is still a very small price to pay for the considerable benefits that the inside-out approach otherwise provides for free. And the irritation can easily be eliminated by using the appropriate class construction tools. See below.</p> <h3>Automating Inside-Out Classes</h3>
<p>Perhaps the most annoying part about building classes in Perl (no matter how the objects are implemented) is that the basic structure of every class is more or less identical. For example, the implementation of the &quot;File::Hierarchy::File&quot; class used in &quot;File::Hierarchy&quot; looks like this:</p>

<pre>    package File::Hierarchy::File;
    {    
        # Objects of this class have the following attributes...
        my %name_of;  # the name of the file
        
        # Constructor takes name of file...
        sub new {
            my ($class, $filename) = @_;
        
            # Bless a scalar to instantiate the new object...
            my $new_object = bless \do{my $anon_scalar}, $class;
        
            # Initialize the object's &quot;name&quot; attribute...
            $name_of{ident $new_object} = $filename;
        
            return $new_object;
        }
        
        # Retrieve name of file...
        sub get_name {
            my ($self) = @_;
        
            return $name_of{ident $self};
        }
        # Clean up attributes when object is destroyed...
        sub DESTROY {
            my ($self) = @_;
            delete $name_of{ident $self};
        }
    }
</pre>
<p>Apart from the actual names of the attributes, and their accessor methods, that's exactly the same structure, and even the same code, as in the &quot;File::Hierarchy&quot; class.</p>
<p>Indeed, the standard infrastructure of <i>every</i> inside-out class looks exactly the same. So it makes sense not to have to rewrite that standard infrastructure code in every separate class.</p>
<p>That's precisely what this module does: it implements the necessary infrastructure for inside-out objects. See below.</p> <h2>INTERFACE</h2> <h3>Exported subroutines</h3>
<dl> 
<dt>&quot;ident()&quot;</dt> 
<dd>Class::Std always exports a subroutine called &quot;ident()&quot;. This subroutine returns a unique integer ID for any object passed to it.</dd>
</dl> <h3>Non-exported subroutines</h3>
<dl> 
<dt>&quot;Class::Std::initialize()&quot;</dt> 
<dd>This subroutine sets up all the infrastructure to support your Class::Std- based class. It is usually called automatically in a &quot;CHECK&quot; block, or (if the &quot;CHECK&quot; block fails to run -- under &quot;mod_perl&quot; or &quot;require Class::Std&quot; or &quot;eval &quot;...&quot;&quot;) during the first constructor call made to a Class::Std-based object. <p>In rare circumstances, you may need to call this subroutine directly yourself. Specifically, if you set up cumulative, restricted, private, or automethodical class methods (see below), and call any of them before you create any objects, then you need to call &quot;Class::Std::initialize()&quot; first.</p> </dd>
</dl> <h3>Methods created automatically</h3>
<p>The following subroutines are installed in any class that uses the Class::Std module.</p>
<dl> 
<dt>&quot;new()&quot;</dt> 
<dd>Every class that loads the Class::Std module automatically has a &quot;new()&quot; constructor, which returns an inside-out object (i.e. a blessed scalar).  <pre>    $obj = MyClass-&gt;new();
    </pre> <p>The constructor can be passed a single argument to initialize the object. This argument must be a hash reference.</p>  <pre>    $obj = MyClass-&gt;new({ name=&gt;'Foo', location=&gt;'bar' });
    </pre> <p>See the subsequent descriptions of the &quot;BUILD()&quot; and &quot;START()&quot; methods and &quot;:ATTR()&quot; trait, for an explanation of how the contents of this optional hash can be used to initialize the object.</p> <p>It is almost always an error to implement your own &quot;new()&quot; in any class that uses Class::Std. You almost certainly want to write a &quot;BUILD()&quot; or &quot;START()&quot; method instead. See below.</p> </dd> 
<dt>&quot;DESTROY()&quot;</dt> 
<dd>Every class that loads the Class::Std module automatically has a &quot;DESTROY()&quot; destructor, which automatically cleans up any attributes declared with the &quot;:ATTR()&quot; trait (see below). <p>It is almost always an error to write your own &quot;DESTROY()&quot; in any class that uses Class::Std. You almost certainly want to write your own &quot;DEMOLISH()&quot; instead. See below.</p> </dd> 
<dt>&quot;AUTOLOAD()&quot;</dt> 
<dd>Every class that loads the Class::Std module automatically has an &quot;AUTOLOAD()&quot; method, which implements the &quot;AUTOMETHOD()&quot; mechanism described below. <p>It is almost always an error to write your own &quot;AUTOLOAD()&quot; in any class that uses Class::Std. You almost certainly want to write your own &quot;AUTOMETHOD()&quot; instead.</p> </dd> 
<dt>&quot;_DUMP()&quot;</dt> 
<dd>This method returns a string that represents the internal state (i.e. the attribute values) of the object on which it's called. Only those attributes which are marked with an &quot;:ATTR&quot; (see below) are reported. Attribute names are reported only if they can be ascertained from an &quot;:init_arg&quot;, &quot;:get&quot;, or &quot;:set&quot; option within the &quot;:ATTR()&quot;. <p>Note that &quot;_DUMP()&quot; is not designed to support full serialization/deserialization of objects. See the separate Class::Std::Storable module (on CPAN) for that.</p> </dd>
</dl> <h3>Methods that can be supplied by the developer</h3>
<p>The following subroutines can be specified as standard methods of a Class::Std class.</p>
<dl> 
<dt>&quot;BUILD()&quot;</dt> 
<dd>When the &quot;new()&quot; constructor of a Class::Std class is called, it automatically calls every method named &quot;BUILD()&quot; in <i>all</i> the classes in the new object's hierarchy. That is, when the constructor is called, it walks the class's inheritance tree (from base classes downwards) and calls every &quot;BUILD()&quot; method it finds along the way. <p>This means that, to initialize any class, you merely need to provide a &quot;BUILD()&quot; method for that class. You don't have to worry about ensuring that any ancestral &quot;BUILD()&quot; methods also get called; the constructor will take care of that.</p> <p>Each &quot;BUILD()&quot; method is called with three arguments: the invocant object, the identifier number of that object, and a reference to (a customized version of) the hash of arguments that was originally passed to the constructor:</p>  <pre>    sub BUILD {
        my ($self, $ident, $args_ref) = @_;
        ...
    }
    </pre> <p>The argument hash is a &quot;customized version&quot; because the module automatically does some fancy footwork to ensure that the arguments are the ones appropriate to the class itself. That's because there's a potential for collisions when Class::Std classes are used in a hierarchy.</p> <p>One of the great advantages of using inside-out classes instead of hash-based classes is that an inside-out base class and an inside-out derived class can then each have an attribute of exactly the same name, which are stored in separate lexical hashes in separate scopes. In a hash-based object that's impossible, because the single hash can't have two attributes with the same key.</p> <p>But that very advantage also presents something of a problem when constructor arguments are themselves passed by hash. If two or more classes in the name hierarchy do happen to have attributes of the same name, the constructor will need two or more initializers with the name key. Which a single hash can't provide.</p> <p>The solution is to allow initializer values to be partitioned into distinct sets, each uniquely named, and which are then passed to the appropriate base class. The easiest way to accomplish that is to pass in a hash of hashes, where each top level key is the name of one of the base classes, and the corresponding value is a hash of initializers specifically for that base class.</p> <p>For example:</p>  <pre>    package Client;
    use Class::Std::Utils;
    {
        my %client_num_of :ATTR;  # Every client has a basic ID number
        my %name_of       :ATTR;
        sub BUILD {
            my ($self, $ident, $arg_ref) = @_;
            $client_num_of{$ident} = $arg_ref-&gt;{'Client'}{client_num};
            $name_of{$ident}       = $arg_ref-&gt;{'Client'}{client_name};
        }
    }
    package Client::Corporate;
    use base qw( Client );
    use Class::Std::Utils;
    {
        my %client_num_of;     # Corporate clients have an additional ID number
        my %corporation_of;
        my %position_of; 
        sub BUILD {
            my ($self, $ident, $arg_ref) = @_;
            $client_num_of{$ident} 
                = $arg_ref-&gt;{'Client::Corporate'}{client_num};
            $corporation_of{$ident}
                = $arg_ref-&gt;{'Client::Corporate'}{corp_name};
            $position_of{$ident}
                = $arg_ref-&gt;{'Client::Corporate'}{position};
        }
    }
    # and later...
    my $new_client 
        = Client::Corporate-&gt;new( {
            'Client' =&gt; { 
                client_num  =&gt; '124C1', 
                client_name =&gt; 'Humperdinck',
            },
            'Client::Corporate' =&gt; { 
                client_num  =&gt; 'F_1692', 
                corp_name   =&gt; 'Florin', 
                position    =&gt; 'CEO',
            },
        });
    </pre> <p>Now each class's &quot;BUILD()&quot; method picks out only the initializer sub-hash whose key is that class's own name. Since every class name is different, the top-level keys of this multi-level initializer hash are guaranteed to be unique. And since no single class can have two identically named attributes, the keys of each second-level hash will be unique as well. If two classes in the hierarchy both need an initializer of the same name (e.g. 'client_num'), those two hash entries will now be in separate sub-hashes, so they will never clash.</p> <p>Class::Std provides an even more sophisticated variation on this functionality, which is generally much more convenient for the users of classes. Classes that use Class::Std infrastructure allow both general and class-specific initializers in the initialization hash. Clients only need to specify classes for those initializers whose names actually are ambiguous. Any other arguments can just be passed directly in the top-level hash:</p>  <pre>    my $new_client 
        = Client::Corporate-&gt;new( {
            client_name =&gt; 'Humperdinck',
            corp_name   =&gt; 'Florin', 
            position    =&gt; 'CEO',
            'Client'            =&gt; { client_num  =&gt; '124C1'  }, 
            'Client::Corporate' =&gt; { client_num  =&gt; 'F_1692' },
        });
    </pre> <p>Class::Std also makes it easy for each class's &quot;BUILD()&quot; to access these class-specific initializer values. Before each &quot;BUILD()&quot; is invoked, the nested hash whose key is the same as the class name is flattened back into the initializer hash itself. That is, &quot;Client::BUILD()&quot; is passed the hash:</p>  <pre>    {
        client_name =&gt; 'Humperdinck',
        corp_name   =&gt; 'Florin', 
        position    =&gt; 'CEO',
        client_num  =&gt; '124C1',   # Flattened from 'Client' nested subhash
        'Client'            =&gt; { client_num  =&gt; '124C1'  }, 
        'Client::Corporate' =&gt; { client_num  =&gt; 'F_1692' },
    }
    </pre> <p>whereas &quot;Client::Corporate::BUILD()&quot; is passed the hash:</p>  <pre>    {
        client_name =&gt; 'Humperdinck',
        corp_name   =&gt; 'Florin', 
        position    =&gt; 'CEO',
        client_num  =&gt; 'F_1692',   # Flattened from 'Client::Corporate' subhash
        'Client'            =&gt; { client_num  =&gt; '124C1'  }, 
        'Client::Corporate' =&gt; { client_num  =&gt; 'F_1692' },
    }
    </pre> <p>This means that the &quot;BUILD()&quot; method for each class can just assume that the correct class-specific initializer values will available at the top level of the hash. For example:</p>  <pre>        sub Client::BUILD {
            my ($self, $ident, $arg_ref) = @_;
            $client_num_of{$ident} = $arg_ref-&gt;{client_num};    # '124C1'
            $name_of{$ident}       = $arg_ref-&gt;{client_name};
        }
        sub Client::Corporate::BUILD {
            my ($self, $ident, $arg_ref) = @_;
            $client_num_of{$ident}  = $arg_ref-&gt;{client_num};   # 'F_1692'
            $corporation_of{$ident} = $arg_ref-&gt;{corp_name};
            $position_of{$ident}    = $arg_ref-&gt;{position};
        }
    </pre> <p>Both classes use the &quot;$arg_ref-&gt;{client_num}&quot; initializer value, but Class::Std automatically arranges for that value to be the right one for each class.</p> <p>Also see the &quot;:ATTR()&quot; marker (described below) for a simpler way of initializing attributes.</p> </dd> 
<dt>&quot;START()&quot;</dt> 
<dd>Once all the &quot;BUILD()&quot; methods of a class have been called and any initialization values or defaults have been subsequently applied to uninitialized attributes, Class::Std arranges for any &quot;START()&quot; methods in the class's hierarchy to be called befre the constructor finishes. That is, after the build and default initialization processes are complete, the constructor walks down the class's inheritance tree a second time and calls every &quot;START()&quot; method it finds along the way. <p>As with &quot;BUILD()&quot;, each &quot;START()&quot; method is called with three arguments: the invocant object, the identifier number of that object, and a reference to (a customized version of) the hash of arguments that was originally passed to the constructor.</p> <p>The main difference between a &quot;BUILD()&quot; method and a &quot;START()&quot; method is that a &quot;BUILD()&quot; method runs before any attribute of the class is auto-initialized or default-initialized, whereas a &quot;START()&quot; method runs after all the attributes of the class (including attributes in derived classes) have been initialized in some way. So if you want to pre-empt the initialization process, write a &quot;BUILD()&quot;. But if you want to do something with the newly created and fully initialized object, write a &quot;START()&quot; instead. Of course, any class can define <i>both</i> a &quot;BUILD()&quot; and a &quot;START()&quot; method, if that happens to be appropriate.</p> </dd> 
<dt>&quot;DEMOLISH()&quot;</dt> 
<dd>The &quot;DESTROY()&quot; method that is automatically provided by Class::Std ensures that all the marked attributes (see the &quot;:ATTR()&quot; marker below) of an object, from all the classes in its inheritance hierarchy, are automatically cleaned up. <p>But, if a class requires other destructor behaviours (e.g. closing filehandles, decrementing allocation counts, etc.) then you may need to specify those explicitly.</p> <p>Whenever an object of a Class::Std class is destroyed, the &quot;DESTROY()&quot; method supplied by Class::Std automatically calls every method named &quot;DEMOLISH()&quot; in <i>all</i> the classes in the new object's hierarchy. That is, when the destructor is called, it walks the class's inheritance tree (from derived classes upwards) and calls every &quot;DEMOLISH()&quot; method it finds along the way.</p> <p>This means that, to clean up any class, you merely need to provide a &quot;DEMOLISH()&quot; method for that class. You don't have to worry about ensuring that any ancestral &quot;DEMOLISH()&quot; methods also get called; the destructor will take care of that.</p> <p>Each &quot;DEMOLISH()&quot; method is called with two arguments: the invocant object, and the identifier number of that object. For example:</p>  <pre>    sub DEMOLISH {
        my ($self, $ident) = @_;
        $filehandle_of{$ident}-&gt;flush();
        $filehandle_of{$ident}-&gt;close();
    }
    </pre> <p>Note that the attributes of the object are cleaned up <i>after</i> the &quot;DEMOLISH()&quot; method is complete, so they may still be used within that method.</p> </dd> 
<dt>&quot;AUTOMETHOD()&quot;</dt> 
<dd>There is a significant problem with Perl's built-in &quot;AUTOLOAD&quot; mechanism: there's no way for a particular &quot;AUTOLOAD()&quot; to say &quot;no&quot;. <p>If two or more classes in a class hierarchy have separate &quot;AUTOLOAD()&quot; methods, then the one belonging to the left-most-depth-first class in the inheritance tree will always be invoked in preference to any others. If it can't handle a particular call, the call will probably fail catastrophically. This means that derived classes can't always be used in place of base classes (a feature known as &quot;Liskov substitutability&quot;) because their inherited autoloading behaviour may be pre-empted by some other unrelated base class on their left in the hierarchy.</p> <p>Class::Std provides a mechanism that solves this problem: the &quot;AUTOMETHOD&quot; method. An <b>AUTOMETHOD()</b> is expected to return either a handler subroutine that implements the requested method functionality, or else an &quot;undef&quot; to indicate that it doesn't know how to handle the request. Class::Std then coordinates every &quot;AUTOMETHOD()&quot; in an object's hierarchy, trying each one in turn until one of them produces a suitable handler.</p> <p>The advantage of this approach is that the first &quot;AUTOMETHOD()&quot; that's invoked doesn't have to disenfranchise every other &quot;AUTOMETHOD()&quot; in the hierarchy. If the first one can't handle a particular method call, it simply declines it and Class::Std tries the next candidate instead.</p> <p>Using &quot;AUTOMETHOD()&quot; instead of &quot;AUTOLOAD()&quot; makes a class cleaner, more robust, and less disruptive in class hierarchies. For example:</p>  <pre>    package Phonebook;
    use Class::Std;
    {
        my %entries_of : ATTR;
        # Any method call is someone's name:
        # so store their phone number or get it...
        sub AUTOMETHOD {
            my ($self, $ident, $number) = @_;
            my $subname = $_;   # Requested subroutine name is passed via $_
            # Return failure if not a get_&lt;name&gt; or set_&lt;name&gt;
            # (Next AUTOMETHOD() in hierarchy will then be tried instead)...
            my ($mode, $name) = $subname =~ m/\A ([gs]et)_(.*) \z/xms
                or return;
            # If get_&lt;name&gt;, return a handler that just returns the old number...
            return sub { return $entries_of{$ident}-&gt;{$name}; }
                if $mode eq 'get';
            # Otherwise, set_&lt;name&gt;, so return a handler that
            # updates the entry and then returns the old number...
            return sub {
                $entries_of{$ident}-&gt;{$name} = $number;
                return;
            };
        }
    }
    # and later...
    my $lbb = Phonebook-&gt;new();
    $lbb-&gt;set_Jenny(867_5309);
    $lbb-&gt;set_Glenn(736_5000);
    print $lbb-&gt;get_Jenny(), &quot;\n&quot;;
    print $lbb-&gt;get_Glenn(), &quot;\n&quot;;
    </pre> <p>Note that, unlike &quot;AUTOLOAD()&quot;, an &quot;AUTOMETHOD()&quot; is called with both the invocant and the invocant's unique &quot;ident&quot; number, followed by the actual arguments that were passed to the method.</p> <p>Note too that the name of the method being called is passed as $_ instead of $AUTOLOAD, and does <i>not</i> have the class name prepended to it, so you don't have to strip that name off the front like almost everyone almost always does in their &quot;AUTOLOAD()&quot;. If your &quot;AUTOMETHOD()&quot; also needs to access the $_ from the caller's scope, that's still available as $CALLER::_.</p> </dd>
</dl> <h3>Variable traits that can be ascribed</h3>
<p>The following markers can be added to the definition of any hash used as an attribute storage within a Class::Std class</p>
<dl> 
<dt>&quot;:ATTR()&quot;</dt> 
<dd>This marker can be used to indicate that a lexical hash is being used to store one particular attribute of all the objects of the class. That is:  <pre>    package File::Hierarchy;
    {
        my %root_of  :ATTR;  
        my %files_of :ATTR;
        
        # etc.
    }
    package File::Hierarchy::File;
    {    
        my %name_of;  :ATTR;
        # etc.
    }
    </pre> <p>Adding the &quot;:ATTR&quot; marker to an attribute hash ensures that the corresponding attribute belonging to each object of the class is automatically cleaned up when the object is destroyed.</p> <p>The &quot;:ATTR&quot; marker can also be given a number of options which automate other attribute-related behaviours. Each of these options consists of a key/value pair, which may be specified in either Perl 5 &quot;fat comma&quot; syntax ( &quot;key =&gt; 'value'&quot; ) or in one of the Perl 6 option syntaxes ( &quot;:key&lt;value&gt;&quot; or &quot;:key('value')&quot; or &quot;:keyXvalueX&quot;).</p> <p>Note that, due to a limitation in Perl itself, the complete &quot;:ATTR&quot; marker, including its options must appear on a single line. interpolate variables into the option values</p> </dd>
</dl> <dl> 
<dt>&quot;:ATTR( :init_arg&lt;initializer_key&gt; )&quot;</dt> 
<dd>This option tells Class::Std which key in the constructor's initializer hash holds the value with which the marked attribute should be initialized. That is, instead of writing:  <pre>    my %rank_of :ATTR;
    sub BUILD {
        my ($self, $ident, $arg_ref) = @_;
        $rank_of{$ident} = $arg_ref-&gt;{rank};
    }
    </pre> <p>you can achieve the same initialization, by having Class::Std <i>automatically</i> pull that entry out of the hash and store it in the right attribute:</p>  <pre>    my %rank_of :ATTR( :init_arg&lt;rank&gt; );
    # No BUILD() method required
    </pre> </dd> 
<dt>&quot;:ATTR( :default&lt;compile_time_default_value&gt; )&quot;</dt> 
<dd>If a marked attribute is not initialized (either directly within a &quot;BUILD()&quot;, or automatically via an &quot;:init_arg&quot; option), the constructor supplied by Class::Std checks to see if a default value was specified for that attribute. If so, that value is assigned to the attribute. <p>So you could replace:</p>  <pre>    my %seen_of :ATTR;
    sub BUILD {
        my ($self, $ident, $arg_ref) = @_;
        $seen_of{$ident} = 0;  # Not seen yet
    }
    </pre> <p>with:</p>  <pre>    my %seen_of :ATTR( :default(0) );
    # No BUILD() required
    </pre> <p>Note that only literal strings and numbers can be used as default values. A common mistake is to write:</p>  <pre>    my %seen_of :ATTR( :default($some_variable) );
    </pre> <p>But variables like this aren't interpolated into &quot;:ATTR&quot; markers (this is a limitation of Perl, not Class::Std).</p> <p>If your attribute needs something more complex, you will have to default initialize it in a &quot;START()&quot; method:</p>  <pre>    my %seen_of :ATTR;
    sub START {
        my ($self, $id, $args_ref) = @_;
        if (!defined $seen_of{$id}) {
            $seen_of{$id} = $some_variable;
        }
    }
    </pre> </dd> 
<dt>&quot;:ATTR( :get&lt;name&gt; )&quot;</dt> 
<dd>If the &quot;:get&quot; option is specified, a read accessor is created for the corresponding attribute. The name of the accessor is &quot;get_&quot; followed by whatever name is specified as the value of the &quot;:get&quot; option. For example, instead of:  <pre>    my %current_count_of :ATTR;
    sub get_count {
        my ($self) = @_;
        return $current_count_of{ident($self)};
    }
    </pre> <p>you can just write:</p>  <pre>    my %count_of :ATTR( :get&lt;count&gt; );
    </pre> <p>Note that there is no way to prevent Class::Std adding the initial &quot;get_&quot; to each accessor name it creates. That's what &quot;standard&quot; means. See Chapter 15 of <i>Perl Best Practices</i> (O'Reilly, 2005) for a full discussion on why accessors should be named this way.</p> </dd> 
<dt>&quot;:ATTR( :set&lt;name&gt; )&quot;</dt> 
<dd>If the &quot;:set&quot; option is specified, a write accessor is created for the corresponding attribute. The name of the accessor is &quot;set_&quot; followed by whatever name is specified as the value of the &quot;:set&quot; option. For example, instead of:  <pre>    my %current_count_of :ATTR;
    sub set_count {
        my ($self, $new_value) = @_;
        croak &quot;Missing new value in call to 'set_count' method&quot;
            unless @_ == 2;
        $current_count_of{ident($self)} = $new_value;
    }
    </pre> <p>you can just write:</p>  <pre>    my %count_of :ATTR( :set&lt;count&gt; );
    </pre> <p>Note that there is no way to prevent Class::Std adding the initial &quot;set_&quot; to each accessor name it creates. Nor is there any way to create a combined &quot;getter/setter&quot; accessor. See Chapter 15 of <i>Perl Best</i> <i>Practices</i> (O'Reilly, 2005) for a full discussion on why accessors should be named and implemented this way.</p> </dd> 
<dt>&quot;:ATTR( :name&lt;name&gt; )&quot;</dt> 
<dd>Specifying the &quot;:name&quot; option is merely a convenient shorthand for specifying all three of &quot;:get&quot;, &quot;:set&quot;, and &quot;:init_arg&quot;.</dd>
</dl> <p>You can, of course, specify two or more arguments in a single &quot;:ATTR()&quot; specification:</p>

<pre>    my %rank_of : ATTR( :init_arg&lt;starting_rank&gt;  :get&lt;rank&gt;  :set&lt;rank&gt; );
</pre> <dl> 
<dt>&quot;:ATTRS()&quot;</dt> 
<dd>This is just another name for the &quot;:ATTR&quot; marker (see above). The plural form is convenient when you want to specify a series of attribute hashes in the same statement:  <pre>    my (
        %name_of,
        %rank_of,
        %snum_of,
        %age_of,
        %unit_of,
        %assignment_of,
        %medals_of,
    ) : ATTRS;
    </pre> </dd>
</dl> <h3>Method traits that can be ascribed</h3>
<p>The following markers can be added to the definition of any subroutine used as a method within a Class::Std class</p>
<dl> 
<dt>&quot;:RESTRICTED()&quot;</dt> 
 
<dt>&quot;:PRIVATE()&quot;</dt> 
<dd>Occasionally, it is useful to be able to create subroutines that can only be accessed within a class's own hierarchy (that is, by derived classes). And sometimes it's even more useful to be able to create methods that can only be called within a class itself. <p>Typically these types of methods are <i>utility</i> methods: subroutines that provide some internal service for a class, or a class hierarchy. Class::Std supports the creation of these kinds of methods by providing two special markers: &quot;:RESTRICTED()&quot; and &quot;:PRIVATE()&quot;.</p> <p>Methods marked &quot;:RESTRICTED()&quot; are modified at the end of the compilation phase so that they throw an exception when called from outside a class's hierarchy. Methods marked &quot;:PRIVATE()&quot; are modified so that they throw an exception when called from outside the class in which they're declared.</p> <p>For example:</p>  <pre>    package DogTag;
    use Class::Std;
    {
        my %ID_of   : ATTR;
        my %rank_of : ATTR;
        my $ID_num = 0;
        sub _allocate_next_ID : RESTRICTED {
            my ($self) = @_;
            $ID_of{ident $self} = $ID_num++;
            return;
        }
        sub _check_rank : PRIVATE {
            my ($rank) = @_;
            return $rank if $VALID_RANK{$rank};
            croak &quot;Unknown rank ($rank) specified&quot;;
        }
        sub BUILD {
            my ($self, $ident, $arg_ref) = @_;
            $self-&gt;_allocate_next_ID();
            $rank_of{$ident} = _check_rank($arg_ref-&gt;{rank});
        }
    }
    </pre> <p>Of course, this code would run exactly the same without the &quot;:RESTRICTED()&quot; and &quot;:PRIVATE()&quot; markers, but they ensure that any attempt to call the two subroutines inappropriately:</p>  <pre>    package main;
    my $dogtag = DogTag-&gt;new({ rank =&gt; 'PFC' });
    $dogtag-&gt;_allocate_next_ID();
    </pre> <p>is suitably punished:</p>  <pre>    Can't call restricted method DogTag::_allocate_next_ID() from class main
    </pre> </dd> 
<dt>&quot;:CUMULATIVE()&quot;</dt> 
<dd>One of the most important advantages of using the &quot;BUILD()&quot; and &quot;DEMOLISH()&quot; mechanisms supplied by Class::Std is that those methods don't require nested calls to their ancestral methods, via the &quot;SUPER&quot; pseudo-class. The constructor and destructor provided by Class::Std take care of the necessary redispatching automatically. Each &quot;BUILD()&quot; method can focus solely on its own responsibilities; it doesn't have to also help orchestrate the cumulative constructor effects across the class hierarchy by remembering to call &quot;$self-&gt;SUPER::BUILD()&quot;. <p>Moreover, calls via &quot;SUPER&quot; can only ever call the method of exactly one ancestral class, which is not sufficient under multiple inheritance.</p> <p>Class::Std provides a different way of creating methods whose effects accumulate through a class hierarchy, in the same way as those of &quot;BUILD()&quot; and &quot;DEMOLISH()&quot; do. Specifically, the module allows you to define your own &quot;cumulative methods&quot;.</p> <p>An ordinary non-cumulative method hides any method of the same name inherited from any base class, so when a non-cumulative method is called, only the most-derived version of it is ever invoked. In contrast, a cumulative method doesn't hide ancestral methods of the same name; it assimilates them. When a cumulative method is called, the most-derived version of it is invoked, then any parental versions, then any grandparental versions, etc. etc, until every cumulative method of the same name throughout the entire hierarchy has been called.</p> <p>For example, you could define a cumulative &quot;describe()&quot; method to the various classes in a simple class hierarchy like so:</p>  <pre>    package Wax::Floor;
    use Class::Std;
    {
        my %name_of    :ATTR( init_arg =&gt; 'name'   );
        my %patent_of  :ATTR( init_arg =&gt; 'patent' );
        sub describe :CUMULATIVE {
            my ($self) = @_;
            print &quot;The floor wax $name_of{ident $self} &quot;,
                  &quot;(patent: $patent_of{ident $self})\n&quot;;
            return;
        }
    }
    package Topping::Dessert;
    use Class::Std;
    {
        my %name_of     :ATTR( init_arg =&gt; 'name'    );
        my %flavour_of  :ATTR( init_arg =&gt; 'flavour' );
        sub describe :CUMULATIVE {
            my ($self) = @_;
            print &quot;The dessert topping $name_of{ident $self} &quot;,
                  &quot;with that great $flavour_of{ident $self} taste!\n&quot;;
            return;
        }
    }
    package Shimmer;
    use base qw( Wax::Floor  Topping::Dessert );
    use Class::Std;
    {
        my %name_of    :ATTR( init_arg =&gt; 'name'   );
        my %patent_of  :ATTR( init_arg =&gt; 'patent' );
        sub describe :CUMULATIVE {
            my ($self) = @_;
            print &quot;New $name_of{ident $self} &quot;,
                  &quot;(patent: $patent_of{ident $self})\n&quot;,
                  &quot;Combining...\n&quot;;
            return;
        }
    }
    </pre> <p>Because the various &quot;describe()&quot; methods are marked as being cumulative, a subsequent call to:</p>  <pre>    my $product 
        = Shimmer-&gt;new({
              name    =&gt; 'Shimmer',
              patent  =&gt; 1562516251,
              flavour =&gt; 'Vanilla',
          });
    $product-&gt;describe();
    </pre> <p>will work its way up through the classes of Shimmer's inheritance tree (in the same order as a destructor call would), calling each &quot;describe()&quot; method it finds along the way. So the single call to &quot;describe()&quot; would invoke the corresponding method in each class, producing:</p>  <pre>    New Shimmer (patent: 1562516251)
    Combining...
    The floor wax Shimmer (patent: 1562516251)
    The dessert topping Shimmer with that great Vanilla taste!
    </pre> <p>Note that the accumulation of &quot;describe()&quot; methods is hierarchical, and dynamic in nature. That is, each class only sees those cumulative methods that are defined in its own package or in one of its ancestors. So calling the same &quot;describe()&quot; on a base class object:</p>  <pre>    my $wax 
        = Wax::Floor-&gt;new({ name=&gt;'Shimmer ', patent=&gt;1562516251 });
    $wax-&gt;describe();
    </pre> <p>only invokes the corresponding cumulative methods from that point on up the hierarchy, and hence only prints:</p>  <pre>    The floor wax Shimmer (patent: 1562516251)
    </pre> <p>Cumulative methods also accumulate their return values. In a list context, they return a (flattened) list that accumulates the lists returned by each individual method invoked.</p> <p>In a scalar context, a set of cumulative methods returns an object that, in a string context, concatenates individual scalar returns to produce a single string. When used as an array reference that same scalar-context-return object acts like an array of the list context values. When used as a hash reference, the object acts like a hash whose keys are the classnames from the object's hierarchy, and whose corresponding values are the return values of the cumulative method from that class.</p> <p>For example, if the classes each have a cumulative method that returns their list of sales features:</p>  <pre>    package Wax::Floor;
    use Class::Std;
    {
        sub feature_list :CUMULATIVE {
            return ('Long-lasting', 'Non-toxic', 'Polymer-based');
        }
    }
    package Topping::Dessert;
    use Class::Std;
    {
        sub feature_list :CUMULATIVE {
            return ('Low-carb', 'Non-dairy', 'Sugar-free');
        }
    }
    package Shimmer;
    use Class::Std;
    use base qw( Wax::Floor  Topping::Dessert );
    {
        sub feature_list :CUMULATIVE {
            return ('Multi-purpose', 'Time-saving', 'Easy-to-use');
        }
    }
    </pre> <p>then calling <b>feature_list()</b> in a list context:</p>  <pre>    my @features = Shimmer-&gt;feature_list();
    print &quot;Shimmer is the @features alternative!\n&quot;;
    </pre> <p>would produce a concatenated list of features, which could then be interpolated into a suitable sales-pitch:</p>  <pre>    Shimmer is the Multi-purpose Time-saving Easy-to-use
    Long-lasting Non-toxic Polymer-based Low-carb Non-dairy
    Sugar-free alternative!
    </pre> <p>It's also possible to specify a set of cumulative methods that start at the base class(es) of the hierarchy and work downwards, the way <b>BUILD()</b> does. To get that effect, you simply mark each method with :CUMULATIVE(BASE FIRST), instead of just :CUMULATIVE. For example:</p>  <pre>    package Wax::Floor;
    use Class::Std;
    {
        sub active_ingredients :CUMULATIVE(BASE FIRST) {
            return &quot;\tparadichlorobenzene, cyanoacrylate, peanuts\n&quot;;
        }
    }
    package Topping::Dessert;
    use Class::Std;
    {
        sub active_ingredients :CUMULATIVE(BASE FIRST) {
            return &quot;\tsodium hypochlorite, isobutyl ketone, ethylene glycol\n&quot;;
        }
    }
    package Shimmer;
    use Class::Std;
    use base qw( Wax::Floor  Topping::Dessert );
    {
        sub active_ingredients :CUMULATIVE(BASE FIRST) {
            return &quot;\taromatic hydrocarbons, xylene, methyl mercaptan\n&quot;;
        }
    }
    </pre> <p>So a scalar-context call to <b>active_ingredients()</b>:</p>  <pre>    my $ingredients = Shimmer-&gt;active_ingredients();
    print &quot;May contain trace amounts of:\n$ingredients&quot;;
    </pre> <p>would start in the base classes and work downwards, concatenating base- class ingredients before those of the derived class, to produce:</p>  <pre>    May contain trace amounts of:
        paradichlorobenzene, cyanoacrylate, peanuts
        sodium hypochlorite, isobutyl ketone, ethylene glycol
        aromatic hydrocarbons, xylene, methyl mercaptan
    </pre> <p>Or, you could treat the return value as a hash:</p>  <pre>    print Data::Dumper::Dumper \%{$ingredients};
    </pre> <p>and see which ingredients came from where:</p>  <pre>    $VAR1 = {
       'Shimmer'
            =&gt; 'aromatic hydrocarbons, xylene, methyl mercaptan',
       'Topping::Dessert'
            =&gt; 'sodium hypochlorite, isobutyl ketone, ethylene glycol',
        'Wax::Floor'
            =&gt; 'Wax: paradichlorobenzene,  hydrogen peroxide, cyanoacrylate',
    };
    </pre> <p>Note that you can't specify both &quot;:CUMULATIVE&quot; and &quot;:CUMULATIVE(BASE FIRST)&quot; on methods of the same name in the same hierarchy. The resulting set of methods would have no well-defined invocation order, so Class::Std throws a compile-time exception instead.</p> </dd> 
<dt>&quot;:STRINGIFY&quot;</dt> 
<dd>If you define a method and add the &quot;:STRINGIFY&quot; marker then that method is used whenever an object of the corresponding class needs to be coerced to a string. In other words, instead of:  <pre>    # Convert object to a string...
    sub as_str {
        ...
    }
    # Convert object to a string automatically in string contexts...
    use overload (
        q{&quot;&quot;}    =&gt; 'as_str',
        fallback =&gt; 1,
    );
    </pre> <p>you can just write:</p>  <pre>    # Convert object to a string (automatically in string contexts)...
    sub as_str : STRINGIFY {
        ...
    }
    </pre> </dd> 
<dt>&quot;:NUMERIFY&quot;</dt> 
<dd>If you define a method and add the &quot;:NUMERIFY&quot; marker then that method is used whenever an object of the corresponding class needs to be coerced to a number. In other words, instead of:  <pre>    # Convert object to a number...
    sub as_num {
        ...
    }
    # Convert object to a string automatically in string contexts...
    use overload (
        q{0+}    =&gt; 'as_num',
        fallback =&gt; 1,
    );
    </pre> <p>you can just write:</p>  <pre>    # Convert object to a number (automatically in numeric contexts)...
    sub as_num : NUMERIFY {
        ...
    }
    </pre> </dd> 
<dt>&quot;:BOOLIFY&quot;</dt> 
<dd>If you define a method and add the &quot;:BOOLIFY&quot; marker then that method is used whenever an object of the corresponding class needs to be coerced to a boolean value. In other words, instead of:  <pre>    # Convert object to a boolean...
    sub as_bool {
        ...
    }
    # Convert object to a boolean automatically in boolean contexts...
    use overload (
        q{bool}    =&gt; 'as_bool',
        fallback =&gt; 1,
    );
    </pre> <p>you can just write:</p>  <pre>    # Convert object to a boolean (automatically in boolean contexts)...
    sub as_bool : BOOLIFY {
        ...
    }
    </pre> </dd> 
<dt>&quot;:SCALARIFY&quot;</dt> 
 
<dt>&quot;:ARRAYIFY&quot;</dt> 
 
<dt>&quot;:HASHIFY&quot;</dt> 
 
<dt>&quot;:GLOBIFY&quot;</dt> 
 
<dt>&quot;:CODIFY&quot;</dt> 
<dd>If a method is defined with one of these markers, then it is automatically called whenever an object of that class is treated as a reference of the corresponding type. <p>For example, instead of:</p>  <pre>    sub as_hash {
        my ($self) = @_;
        return {
            age      =&gt; $age_of{ident $self},
            shoesize =&gt; $shoe_of{ident $self},
        };
    }
    use overload (
        '%{}'    =&gt; 'as_hash',
        fallback =&gt; 1,
    );
    </pre> <p>you can just write:</p>  <pre>    sub as_hash : HASHIFY {
        my ($self) = @_;
        return {
            age      =&gt; $age_of{ident $self},
            shoesize =&gt; $shoe_of{ident $self},
        };
    }
    </pre> <p>Likewise for methods that allow an object to be treated as a scalar reference (&quot;:SCALARIFY&quot;), a array reference (&quot;:ARRAYIFY&quot;), a subroutine reference (&quot;:CODIFY&quot;), or a typeglob reference (&quot;:GLOBIFY&quot;).</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Can't find class %s</dt> 
<dd>You tried to call the <b>Class::Std::new()</b> constructor on a class that isn't built using Class::Std. Did you forget to write &quot;use Class::Std&quot; after the package declaration?</dd> 
<dt>Argument to %s-&gt;<b>new()</b> must be hash reference</dt> 
<dd>The constructors created by Class::Std require all initializer values to be passed in a hash, but you passed something that wasn't a hash. Put your constructor arguments in a hash.</dd> 
<dt>Missing initializer label for %s: %s</dt> 
<dd>You specified that one or more attributes had initializer values (using the &quot;init&quot; argument inside the attribute's &quot;ATTR&quot; marker), but then failed to pass in the corresponding initialization value. Often this happens because the initialization value <i>was</i> passed, but the key specifying the attribute name was misspelled.</dd> 
<dt>Can't make anonymous subroutine cumulative</dt> 
<dd>You attempted to use the &quot;:CUMULATIVE&quot; marker on an anonymous subroutine. But that marker can only be applied to the named methods of a class. Convert the anonymous subroutine to a named subroutine, or find some other way to make it interoperate with other methods.</dd> 
<dt>Conflicting definitions for cumulative method: %s</dt> 
<dd>You defined a &quot;:CUMULATIVE&quot; and a &quot;:CUMULATIVE(BASE FIRST)&quot; method of the same name in two classes within the same hierarchy. Since methods can only be called going strictly up through the hierarchy or going strictly down through the hierarchy, specifying both directions is obviously a mistake. Either rename one of the methods, or decide whether they should accumulate upwards or downwards.</dd> 
<dt>Missing new value in call to 'set_%s' method</dt> 
<dd>You called an attribute setter method without providing a new value for the attribute. Often this happens because you passed an array that happened to be empty. Make sure you pass an actual value.</dd> 
<dt>Can't locate %s method &quot;%s&quot; via package %s</dt> 
<dd>You attempted to call a method on an object but no such method is defined anywhere in the object's class hierarchy. Did you misspell the method name, or perhaps misunderstand which class the object belongs to?</dd> 
<dt>%s method %s declared but not defined</dt> 
<dd>A method was declared with a &quot;:RESTRICTED&quot; or &quot;:PRIVATE&quot;, like so:  <pre>    sub foo :RESTRICTED;
    sub bar :PRIVATE;
    </pre> <p>But the actual subroutine was not defined by the end of the compilation phase, when the module needed it so it could be rewritten to restrict or privatize it.</p> </dd> 
<dt>Can't call restricted method %s from class %s</dt> 
<dd>The specified method was declared with a &quot;:RESTRICTED&quot; marker but subsequently called from outside its class hierarchy. Did you call the wrong method, or the right method from the wrong place?</dd> 
<dt>Can't call private method %s from class %s</dt> 
<dd>The specified method was declared with a &quot;:PRIVATE&quot; marker but subsequently called from outside its own class. Did you call the wrong method, or the right method from the wrong place?</dd> 
<dt>Internal error: %s</dt> 
<dd>Your code is okay, but it uncovered a bug in the Class::Std module. &quot;BUGS AND LIMITATIONS&quot; explains how to report the problem.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Class::Std requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Class::Std depends on the following modules:</p>
<ul> <li>version</li> <li>Scalar::Util</li> <li>Data::Dumper</li>
</ul> <h2>INCOMPATIBILITIES</h2>
<p>Incompatible with the Attribute::Handlers module, since both define meta-attributes named :ATTR.</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Does not handle threading (including &quot;fork()&quot; under Windows).</li> <li>&quot;:ATTR&quot; declarations must all be on the same line (due to a limitation in Perl itself).</li> <li>&quot;:ATTR&quot; declarations cannot include variables, since these are not interpolated into the declaration (a limitation in Perl itself).</li>
</ul>
<p>Please report any bugs or feature requests to &quot;bug-class-std@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>ALTERNATIVES</h2>
<p>Inside-out objects are gaining in popularity and there are now many other modules that implement frameworks for building inside-out classes. These include:</p>
<dl> 
<dt>Object::InsideOut</dt> 
<dd>Array-based objects, with support for threading. Many excellent features (especially thread-safety), but slightly less secure than Class::Std, due to non-encapsulation of attribute data addressing.</dd> 
<dt>Class::InsideOut</dt> 
<dd>A minimalist approach to building inside-out classes.</dd> 
<dt>Lexical::Attributes</dt> 
<dd>Uses source filters to provide a near-Perl 6 approach to declaring inside-out classes.</dd> 
<dt>Class::Std::Storable</dt> 
<dd>Adds serialization/deserialization to Class::Std.</dd>
</dl> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>Portions of the documentation from &quot;Perl Best Practices&quot; copyright (c) 2005 by O'Reilly Media, Inc. and reprinted with permission.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
