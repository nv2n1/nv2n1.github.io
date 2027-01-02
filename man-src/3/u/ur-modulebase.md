---
title: "UR::ModuleBase(3)"
name: "ur-modulebase"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-modulebase/"
description: "UR::ModuleBase – Methods common to all UR classes and object instances."
---

<p>UR::ModuleBase – Methods common to all UR classes and object instances.</p> <h2>DESCRIPTION</h2>
<p>This is a base class for packages, classes, and objects which need to manage basic functionality in the UR framework such as inheritance, AUTOLOAD/AUTOSUB methods, error/status/warning/etc messages.</p>
<p>UR::ModuleBase is in the @ISA list for UR::Object, but UR::ModuleBase is not a formal UR class.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;class&quot;</dt> 
<dd> <pre>  $class = $obj-&gt;class;
    </pre> <p>This returns the class name of a class or an object as a string. It is exactly equivalent to:</p>  <pre>    (ref($self) ? ref($self) : $self)
    </pre> </dd> 
<dt>&quot;super_can&quot;</dt> 
<dd> <pre>  $sub_ref = $obj-&gt;super_can('func');
    </pre> <p>This method determines if any of the super classes of the $obj object can perform the method &quot;func&quot;. If any one of them can, reference to the subroutine that would be called (determined using a depth-first search of the @ISA array) is returned. If none of the super classes provide a method named &quot;func&quot;, &quot;undef&quot; is returned.</p> </dd> 
<dt>&quot;inheritance&quot;</dt> 
<dd> <pre>  @classes = $obj-&gt;inheritance;
    </pre> <p>This method returns a depth-first list of all the classes (packages) that the class that $obj was blessed into inherits from. This order is the same order as is searched when searching for inherited methods to execute. If the class has no super classes, an empty list is returned. The &quot;UNIVERSAL&quot; class is not returned unless explicitly put into the @ISA array by the class or one of its super classes.</p> </dd> 
<dt>&quot;parent_classes&quot;</dt> 
<dd> <pre>  MyClass-&gt;parent_classes;
    </pre> <p>This returns the immediate parent class, or parent classes in the case of multiple inheritance. In no case does it follow the inheritance hierarchy as -&gt;<b>inheritance()</b> does.</p> </dd> 
<dt>&quot;base_dir&quot;</dt> 
<dd> <pre>  MyModule-&gt;base_dir;
    </pre> <p>This returns the base directory for a given module, in which the modules's supplemental data will be stored, such as config files and glade files, data caches, etc.</p> <p>It uses %INC.</p> </dd> 
<dt>methods</dt> 
<dd>Undocumented.</dd> 
<dt>&quot;context_return&quot;</dt> 
<dd> <pre>  return MyClass-&gt;context_return(@return_values);
    </pre> <p>Attempts to return either an array or scalar based on the calling context. Will die if called in scalar context and @return_values has more than 1 element.</p> </dd>
</dl> <h2>&quot;AUTOLOAD&quot;</h2>
<p>This package implements AUTOLOAD so that derived classes can use AUTOSUB instead of AUTOLOAD.</p>
<p>When a class or object has a method called which is not found in the final class or any derived classes, perl checks up the tree for AUTOLOAD. We implement AUTOLOAD at the top of the tree, and then check each class in the tree in order for an AUTOSUB method. Where a class implements AUTOSUB, it will receive a function name as its first parameter, and it is expected to return either a subroutine reference, or undef. If undef is returned then the inheritance tree search will continue. If a subroutine reference is returned it will be executed immediately with the @_ passed into AUTOLOAD. Typically, AUTOSUB will be used to generate a subroutine reference, and will then associate the subref with the function name to avoid repeated calls to AUTOLOAD and AUTOSUB.</p>
<p>Why not use AUTOLOAD directly in place of AUTOSUB?</p>
<p>On an object with a complex inheritance tree, AUTOLOAD is only found once, after which, there is no way to indicate that the given AUTOLOAD has failed and that the inheritance tree trek should continue for other AUTOLOADS which might implement the given method.</p>
<p>Example:</p>

<pre>    package MyClass;
    our @ISA = ('UR');
    ##- use UR;    
    
    sub AUTOSUB
    {
        my $sub_name = shift;        
        if ($sub_name eq 'foo')
        {
            *MyClass::foo = sub { print &quot;Calling MyClass::foo()\n&quot; };
            return \&amp;MyClass::foo;
        }
        elsif ($sub_name eq 'bar')
        {
            *MyClass::bar = sub { print &quot;Calling MyClass::bar()\n&quot; };
            return \&amp;MyClass::bar;
        }
        else
        { 
            return;
        }
    }
    package MySubClass;
    our @ISA = ('MyClass');
    
    sub AUTOSUB
    {
        my $sub_name = shift;
        if ($sub_name eq 'baz')
        {
            *MyClass::baz = sub { print &quot;Calling MyClass::baz()\n&quot; };
            return \&amp;MyClass::baz;
        }
        else
        { 
            return;
        }
    }
    package main;
    
    my $obj = bless({},'MySubClass');    
    $obj-&gt;foo;
    $obj-&gt;bar;
    $obj-&gt;baz;
</pre> <h2>MESSAGING</h2>
<p>UR::ModuleBase implements several methods for sending and storing error, warning and status messages to the user.</p>

<pre>  # common usage
  sub foo {
      my $self = shift;
      ...
      if ($problem) {
          $self-&gt;error_message(&quot;Something went wrong...&quot;);
          return;
      }
      return 1;
  }
  unless ($obj-&gt;foo) {
      print LOG $obj-&gt;error_message();
  }
</pre> <h3>Messaging Methods</h3>
<dl> 
<dt>message_types</dt> 
<dd> <pre>  @types = UR::ModuleBase-&gt;message_types;
  UR::ModuleBase-&gt;message_types(@more_types);
    </pre> <p>With no arguments, this method returns all the types of messages that this class handles. With arguments, it adds a new type to the list.</p> <p>Standard message types are fatal, error, status, warning, debug and usage.</p> <p>Note that the addition of new types is not fully supported/implemented yet.</p> </dd>
</dl>
<p>For each message type, several methods are created for sending and retrieving messages, registering a callback to run when messages are sent, controlling whether the messages are printed on the terminal, and whether the messages are queued up.</p>
<p>For example, for the &quot;error&quot; message type, these methods are created:</p>
<dl> 
<dt>error_message</dt> 
<dd> <pre>    $obj-&gt;error_message(&quot;Something went wrong...&quot;);
    $obj-&gt;error_message($format, @list);
    $msg = $obj-&gt;error_message();
    </pre> <p>When called with one or more arguments, it sends an error message to the object. The error_message_callback will be run, if one is registered, and the message will be printed to the terminal. When given a single argument, it will be passed through unmodified. When given multiple arguments, error_message will assume the first is a format string and the remainder are parameters to sprintf. When called with no arguments, the last message sent will be returned. If the message is &quot;undef&quot; then no message is printed or queued, and the next time error_message is run as an accessor, it will return undef.</p> <p>Note that fatal_message() will throw an exception at the point it appears in the program. This exception, like others, is trappable bi &quot;eval&quot;.</p> </dd> 
<dt>dump_error_messages</dt> 
<dd> <pre>    $obj-&gt;dump_error_messages(0);
    $flag = $obj-&gt;dump_error_messages();
    </pre> <p>Get or set the flag which controls whether messages sent via error_message() is printed to the terminal. This flag defaults to true for warning and error messages, and false for others.</p> <p>Note that fatal_message() messages and exceptions do not honor the value of dump_fatal_messages(), and always print their message and throw their exception unless trapped with an &quot;eval&quot;.</p> </dd> 
<dt>queue_error_messages</dt> 
<dd> <pre>    $obj-&gt;queue_error_messages(0);
    $flag = $obj-&gt;queue_error_messages();
    </pre> <p>Get or set the flag which control whether messages send via error_message() are saved into a list. If true, every message sent is saved and can be retrieved with <b>error_messages()</b> or <b>error_messages_arrayref()</b>. This flag defaults to false for all message types.</p> </dd> 
<dt>error_messages_callback</dt> 
<dd> <pre>    $obj-&gt;error_messages_callback($subref);
    $subref = $obj-&gt;error_messages_callback();
    </pre> <p>Get or set the callback run whenever an error_message is sent. This callback is run with two arguments: The object or class <b>error_message()</b> was called on, and a string containing the message. This callback is run before the message is printed to the terminal or queued into its list. The callback can modify the message (by writing to $_[1]) and affect the message that is printed or queued. If $_[1] is set to &quot;undef&quot;, then no message is printed or queued, and the last recorded message is set to undef as when calling error_message with undef as the argument.</p> </dd> 
<dt>error_messages</dt> 
<dd> <pre>    @list = $obj-&gt;error_messages();
    </pre> <p>If the queue_error_messages flag is on, then this method returns the entire list of queued messages.</p> <p>When called as an instance method, it returns the errors queued only on that object. When called as a class method, it returns the errors queued on that class, all it's subclasses, and all instances of that class or subclasses.</p> </dd> 
<dt>error_messages_arrayref</dt> 
<dd> <pre>    $listref = $obj-&gt;error_messages_arrayref();
    </pre> <p>If the queue_error_messages flag is on, then this method returns a reference to the actual list where messages get queued. This list can be manipulated to add or remove items.</p> </dd> 
<dt>error_message_source</dt> 
<dd> <pre>    %source_info = $obj-&gt;error_message_source
    </pre> <p>Returns a hash of information about the most recent call to error_message. The key &quot;error_message&quot; contains the message. The keys error_package, error_file, error_line and error_subroutine contain info about the location in the code where <b>error_message()</b> was called.</p> </dd> 
<dt>error_package</dt> 
 
<dt>error_file</dt> 
 
<dt>error_line</dt> 
 
<dt>error_subroutine</dt> 
<dd>These methods return the same data as $obj-&gt;<b>error_message_source()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>UR</b>(3)</p>
