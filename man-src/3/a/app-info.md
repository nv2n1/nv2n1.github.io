---
title: "App::Info(3)"
name: "app-info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info/"
description: "App::Info – Information about software packages on a system"
---

<p>App::Info – Information about software packages on a system</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Category::FooApp;
  my $app = App::Info::Category::FooApp-&gt;new;
  if ($app-&gt;installed) {
      print "App name: ", $app-&gt;name, "\n";
      print "Version:  ", $app-&gt;version, "\n";
      print "Bin dir:  ", $app-&gt;bin_dir, "\n";
  } else {
      print "App not installed on your system. :-(\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>App::Info is an abstract base class designed to provide a generalized interface for subclasses that provide meta data about software packages installed on a system. The idea is that these classes can be used in Perl application installers in order to determine whether software dependencies have been fulfilled, and to get necessary meta data about those software packages.</p>
<p>App::Info provides an event model for handling events triggered by App::Info subclasses. The events are classified as &quot;info&quot;, &quot;error&quot;, &quot;unknown&quot;, and &quot;confirm&quot; events, and multiple handlers may be specified to handle any or all of these event types. This allows App::Info clients to flexibly handle events in any way they deem necessary. Implementing new event handlers is straight-forward, and use the triggering of events by App::Info subclasses is likewise kept easy-to-use.</p>
<p>A few sample subclasses are provided with the distribution, but others are invited to write their own subclasses and contribute them to the CPAN. Contributors are welcome to extend their subclasses to provide more information relevant to the application for which data is to be provided (see App::Info::HTTPD::Apache for an example), but are encouraged to, at a minimum, implement the abstract methods defined here and in the category abstract base classes (e.g., App::Info::HTTPD and App::Info::Lib). See Subclassing for more information on implementing new subclasses.</p> <h2>INTERFACE</h2>
<p>This section documents the public interface of App::Info.</p> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $app = App::Info::Category::FooApp-&gt;new(@params);
</pre>
<p>Constructs an App::Info object and returns it. The @params arguments define attributes that can be used to help the App::Info object search for application information on the file system, as well as how the App::Info object will respond to certain events. The event parameters correspond to their like-named methods. See the &quot;Event Handler Object Methods&quot; section for more information on App::Info events and how to handle them. The search parameters that can be passed to &quot;new()&quot; are:</p>
<dl> 
<dt>search_exe_names</dt> 
<dd>An array reference of possible names for binary executables. These may be used by subclasses to search for application programs that can be used to retrieve application information, such as version numbers. The subclasses generally provide reasonable defaults for most cases.</dd> 
<dt>search_bin_dirs</dt> 
<dd>An array reference of local directories in which to search for executables. These may be used to search for the value of the &quot;bin_dir&quot; attribute in addition to and in preference to the defaults used by each subclass.</dd> 
<dt>search_lib_names</dt> 
<dd>An array reference of possible names for library files. These may be used by subclasses to search for library files for the application. The subclasses generally provide reasonable defaults for most cases.</dd> 
<dt>search_so_lib_names</dt> 
<dd>An array reference of possible names for shared object library files. These may be used by subclasses to search for shared object library files for the application. The subclasses generally provide reasonable defaults for most cases.</dd> 
<dt>search_lib_dirs</dt> 
<dd>An array reference of local directories in which to search for libraries. These may be used to search for the value of the &quot;lib_dir&quot; and &quot;so_lib_dir&quot; attributes in addition to and in preference to the defaults used by each subclass.</dd> 
<dt>search_inc_names</dt> 
<dd>An array reference of possible names for include files. These may be used by subclasses to search for include files for the application. The subclasses generally provide reasonable defaults for most cases.</dd> 
<dt>search_inc_dirs</dt> 
<dd>An array reference of local directories in which to search for include files. These may be used to search for the value of the &quot;inc_dir&quot; attribute in addition to and in preference to the defaults used by each subclass.</dd>
</dl>
<p>The parameters to &quot;new()&quot; for the different types of App::Info events are:</p>
<dl> 
<dt>on_info</dt> 
 
<dt>on_error</dt> 
 
<dt>on_unknown</dt> 
 
<dt>on_confirm</dt> 

</dl>
<p>When passing event handlers to &quot;new()&quot;, the list of handlers for each type should be an anonymous array, for example:</p>

<pre>  my $app = App::Info::Category::FooApp-&gt;new( on_info =&gt; \@handlers );
</pre> <h3>Meta Data Object Methods</h3>
<p>These are abstract methods in App::Info and must be provided by its subclasses. They provide the essential meta data of the software package supported by the App::Info subclass.</p>
<p><i>key_name</i></p>

<pre>  my $key_name = $app-&gt;key_name;
</pre>
<p>Returns a string that uniquely identifies the software for which the App::Info subclass provides data. This value should be unique across all App::Info classes. Typically, it's simply the name of the software.</p>
<p><i>installed</i></p>

<pre>  if ($app-&gt;installed) {
      print &quot;App is installed.\n&quot;
  } else {
      print &quot;App is not installed.\n&quot;
  }
</pre>
<p>Returns a true value if the application is installed, and a false value if it is not.</p>
<p><i>name</i></p>

<pre>  my $name = $app-&gt;name;
</pre>
<p>Returns the name of the application.</p>
<p><i>version</i></p>

<pre>  my $version = $app-&gt;version;
</pre>
<p>Returns the full version number of the application.</p>
<p><i>major_version</i></p>

<pre>  my $major_version = $app-&gt;major_version;
</pre>
<p>Returns the major version number of the application. For example, if &quot;version()&quot; returns &quot;7.1.2&quot;, then this method returns &quot;7&quot;.</p>
<p><i>minor_version</i></p>

<pre>  my $minor_version = $app-&gt;minor_version;
</pre>
<p>Returns the minor version number of the application. For example, if &quot;version()&quot; returns &quot;7.1.2&quot;, then this method returns &quot;1&quot;.</p>
<p><i>patch_version</i></p>

<pre>  my $patch_version = $app-&gt;patch_version;
</pre>
<p>Returns the patch version number of the application. For example, if &quot;version()&quot; returns &quot;7.1.2&quot;, then this method returns &quot;2&quot;.</p>
<p><i>bin_dir</i></p>

<pre>  my $bin_dir = $app-&gt;bin_dir;
</pre>
<p>Returns the full path the application's bin directory, if it exists.</p>
<p><i>executable</i></p>

<pre>  my $executable = $app-&gt;executable;
</pre>
<p>Returns the full path the application's bin directory, if it exists.</p>
<p><i>inc_dir</i></p>

<pre>  my $inc_dir = $app-&gt;inc_dir;
</pre>
<p>Returns the full path the application's include directory, if it exists.</p>
<p><i>lib_dir</i></p>

<pre>  my $lib_dir = $app-&gt;lib_dir;
</pre>
<p>Returns the full path the application's lib directory, if it exists.</p>
<p><i>so_lib_dir</i></p>

<pre>  my $so_lib_dir = $app-&gt;so_lib_dir;
</pre>
<p>Returns the full path the application's shared library directory, if it exists.</p>
<p><i>home_url</i></p>

<pre>  my $home_url = $app-&gt;home_url;
</pre>
<p>The URL for the software's home page.</p>
<p><i>download_url</i></p>

<pre>  my $download_url = $app-&gt;download_url;
</pre>
<p>The URL for the software's download page.</p> <h3>Search Attributes</h3>
<p>These methods return lists of things to look for on the local file system when searching for application programs, library files, and include files. They are empty by default, since each subclass generally relies on its own settings, but you can add your own as preferred search parameters by specifying them as parameters to the &quot;new()&quot; constructor.</p>
<p><i>exe_names</i></p>

<pre>  my @search_exe_names = $app-&gt;search_exe_names;
</pre>
<p>Returns a list of possible names for an executable. Typically used by the &quot;new()&quot; constructor to search for an executable to execute and collect application info.</p>
<p><i>search_bin_dirs</i></p>

<pre>  my @search_bin_dirs = $app-&gt;search_bin_dirs;
</pre>
<p>Returns a list of possible directories in which to search an executable. Typically used by the &quot;new()&quot; constructor to find an executable to execute and collect application info. The found directory will also generally then be returned by the &quot;bin_dir&quot; method.</p>
<p><i>lib_names</i></p>

<pre>  my @search_lib_names = $app-&gt;search_lib_names;
</pre>
<p>Returns a list of possible names for library files. Typically used by the &quot;lib_dir()&quot; method to find library files.</p>
<p><i>so_lib_names</i></p>

<pre>  my @search_so_lib_names = $app-&gt;search_so_lib_names;
</pre>
<p>Returns a list of possible names for library files. Typically used by the &quot;so_lib_dir()&quot; method to find shared object library files.</p>
<p><i>search_lib_dirs</i></p>

<pre>  my @search_lib_dirs = $app-&gt;search_lib_dirs;
</pre>
<p>Returns a list of possible directories in which to search for libraries. Typically used by the &quot;lib_dir()&quot; and &quot;so_lib_dir()&quot; methods to find library files.</p>
<p><i>inc_names</i></p>

<pre>  my @search_inc_names = $app-&gt;search_inc_names;
</pre>
<p>Returns a list of possible names for include files. Typically used by the &quot;inc_dir()&quot; method to find include files.</p>
<p><i>search_inc_dirs</i></p>

<pre>  my @search_inc_dirs = $app-&gt;search_inc_dirs;
</pre>
<p>Returns a list of possible directories in which to search for includes. Typically used by the &quot;inc_dir()&quot; method to find include files.</p> <h3>Event Handler Object Methods</h3>
<p>These methods provide control over App::Info event handling. Events can be handled by one or more objects of subclasses of App::Info::Handler. The first to return a true value will be the last to execute. This approach allows handlers to be stacked, and makes it relatively easy to create new handlers. App::Info::Handler for information on writing event handlers.</p>
<p>Each of the event handler methods takes a list of event handlers as its arguments. If none are passed, the existing list of handlers for the relevant event type will be returned. If new handlers are passed in, they will be returned.</p>
<p>The event handlers may be specified as one or more objects of the App::Info::Handler class or subclasses, as one or more strings that tell App::Info construct such handlers itself, or a combination of the two. The strings can only be used if the relevant App::Info::Handler subclasses have registered strings with App::Info. For example, the App::Info::Handler::Print class included in the App::Info distribution registers the strings &quot;stderr&quot; and &quot;stdout&quot; when it starts up. These strings may then be used to tell App::Info to construct App::Info::Handler::Print objects that print to STDERR or to STDOUT, respectively. See the App::Info::Handler subclasses for what strings they register with App::Info.</p>
<p><i>on_info</i></p>

<pre>  my @handlers = $app-&gt;on_info;
  $app-&gt;on_info(@handlers);
</pre>
<p>Info events are triggered when the App::Info subclass wants to send an informational status message. By default, these events are ignored, but a common need is for such messages to simply print to STDOUT. Use the App::Info::Handler::Print class included with the App::Info distribution to have info messages print to STDOUT:</p>

<pre>  use App::Info::Handler::Print;
  $app-&gt;on_info('stdout');
  # Or:
  my $stdout_handler = App::Info::Handler::Print-&gt;new('stdout');
  $app-&gt;on_info($stdout_handler);
</pre>
<p><i>on_error</i></p>

<pre>  my @handlers = $app-&gt;on_error;
  $app-&gt;on_error(@handlers);
</pre>
<p>Error events are triggered when the App::Info subclass runs into an unexpected but not fatal problem. (Note that fatal problems will likely throw an exception.) By default, these events are ignored. A common way of handling these events is to print them to STDERR, once again using the App::Info::Handler::Print class included with the App::Info distribution:</p>

<pre>  use App::Info::Handler::Print;
  my $app-&gt;on_error('stderr');
  # Or:
  my $stderr_handler = App::Info::Handler::Print-&gt;new('stderr');
  $app-&gt;on_error($stderr_handler);
</pre>
<p>Another approach might be to turn such events into fatal exceptions. Use the included App::Info::Handler::Carp class for this purpose:</p>

<pre>  use App::Info::Handler::Carp;
  my $app-&gt;on_error('croak');
  # Or:
  my $croaker = App::Info::Handler::Carp-&gt;new('croak');
  $app-&gt;on_error($croaker);
</pre>
<p><i>on_unknown</i></p>

<pre>  my @handlers = $app-&gt;on_unknown;
  $app-&gt;on_uknown(@handlers);
</pre>
<p>Unknown events are triggered when the App::Info subclass cannot find the value to be returned by a method call. By default, these events are ignored. A common way of handling them is to have the application prompt the user for the relevant data. The App::Info::Handler::Prompt class included with the App::Info distribution can do just that:</p>

<pre>  use App::Info::Handler::Prompt;
  my $app-&gt;on_unknown('prompt');
  # Or:
  my $prompter = App::Info::Handler::Prompt;
  $app-&gt;on_unknown($prompter);
</pre>
<p>See App::Info::Handler::Prompt for information on how it works.</p>
<p><i>on_confirm</i></p>

<pre>  my @handlers = $app-&gt;on_confirm;
  $app-&gt;on_confirm(@handlers);
</pre>
<p>Confirm events are triggered when the App::Info subclass has found an important piece of information (such as the location of the executable it'll use to collect information for the rest of its methods) and wants to confirm that the information is correct. These events will most often be triggered during the App::Info subclass object construction. Here, too, the App::Info::Handler::Prompt class included with the App::Info distribution can help out:</p>

<pre>  use App::Info::Handler::Prompt;
  my $app-&gt;on_confirm('prompt');
  # Or:
  my $prompter = App::Info::Handler::Prompt;
  $app-&gt;on_confirm($prompter);
</pre> <h2>SUBCLASSING</h2>
<p>As an abstract base class, App::Info is not intended to be used directly. Instead, you'll use concrete subclasses that implement the interface it defines. These subclasses each provide the meta data necessary for a given software package, via the interface outlined above (plus any additional methods the class author deems sensible for a given application).</p>
<p>This section describes the facilities App::Info provides for subclassing. The goal of the App::Info design has been to make subclassing straight-forward, so that developers can focus on gathering the data they need for their application and minimize the work necessary to handle unknown values or to confirm values. As a result, there are essentially three concepts that developers need to understand when subclassing App::Info: organization, utility methods, and events.</p> <h3>Organization</h3>
<p>The organizational idea behind App::Info is to name subclasses by broad software categories. This approach allows the categories themselves to function as abstract base classes that extend App::Info, so that they can specify more methods for all of their base classes to implement. For example, App::Info::HTTPD has specified the &quot;httpd_root()&quot; abstract method that its subclasses must implement. So as you get ready to implement your own subclass, think about what category of software you're gathering information about. New categories can be added as necessary.</p> <h3>Utility Methods</h3>
<p>Once you've decided on the proper category, you can start implementing your App::Info concrete subclass. As you do so, take advantage of App::Info::Util, wherein I've tried to encapsulate common functionality to make subclassing easier. I found that most of what I was doing repetitively was looking for files and directories, and searching through files. Thus, App::Info::Util subclasses File::Spec in order to offer easy access to commonly-used methods from that class, e.g., &quot;path()&quot;. Plus, it has several of its own methods to assist you in finding files and directories in lists of files and directories, as well as methods for searching through files and returning the values found in those files. See App::Info::Util for more information, and the App::Info subclasses in this distribution for usage examples.</p>
<p>I recommend the use of a package-scoped lexical App::Info::Util object. That way it's nice and handy when you need to carry out common tasks. If you find you're doing something over and over that's not already addressed by an App::Info::Util method, consider submitting a patch to App::Info::Util to add the functionality you need.</p> <h3>Events</h3>
<p>Use the methods described below to trigger events. Events are designed to provide a simple way for App::Info subclass developers to send status messages and errors, to confirm data values, and to request a value when the class cannot determine a value itself. Events may optionally be handled by module users who assign App::Info::Handler subclass objects to your App::Info subclass object using the event handling methods described in the &quot;Event Handler Object Methods&quot; section.</p>
<p><i>info</i></p>

<pre>  $self-&gt;info(@message);
</pre>
<p>Use this method to display status messages for the user. You may wish to use it to inform users that you're searching for a particular file, or attempting to parse a file or some other resource for the data you need. For example, a common use might be in the object constructor: generally, when an App::Info object is created, some important initial piece of information is being sought, such as an executable file. That file may be in one of many locations, so it makes sense to let the user know that you're looking for it:</p>

<pre>  $self-&gt;info(&quot;Searching for executable&quot;);
</pre>
<p>Note that, due to the nature of App::Info event handlers, your informational message may be used or displayed any number of ways, or indeed not at all (as is the default behavior).</p>
<p>The @message will be joined into a single string and stored in the &quot;message&quot; attribute of the App::Info::Request object passed to info event handlers.</p>
<p><i>error</i></p>

<pre>  $self-&gt;error(@error);
</pre>
<p>Use this method to inform the user that something unexpected has happened. An example might be when you invoke another program to parse its output, but it's output isn't what you expected:</p>

<pre>  $self-&gt;error(&quot;Unable to parse version from `/bin/myapp -c`&quot;);
</pre>
<p>As with all events, keep in mind that error events may be handled in any number of ways, or not at all.</p>
<p>The @erorr will be joined into a single string and stored in the &quot;message&quot; attribute of the App::Info::Request object passed to error event handlers. If that seems confusing, think of it as an &quot;error message&quot; rather than an &quot;error error.&quot; :-)</p>
<p><i>unknown</i></p>

<pre>  my $val = $self-&gt;unknown(@params);
</pre>
<p>Use this method when a value is unknown. This will give the user the option -- assuming the appropriate handler handles the event -- to provide the needed data. The value entered will be returned by &quot;unknown()&quot;. The parameters are as follows:</p>
<dl> 
<dt>key</dt> 
<dd>The &quot;key&quot; parameter uniquely identifies the data point in your class, and is used by App::Info to ensure that an unknown event is handled only once, no matter how many times the method is called. The same value will be returned by subsequent calls to &quot;unknown()&quot; as was returned by the first call, and no handlers will be activated. Typical values are &quot;version&quot; and &quot;lib_dir&quot;.</dd> 
<dt>prompt</dt> 
<dd>The &quot;prompt&quot; parameter is the prompt to be displayed should an event handler decide to prompt for the appropriate value. Such a prompt might be something like &quot;Path to your httpd executable?&quot;. If this parameter is not provided, App::Info will construct one for you using your class' &quot;key_name()&quot; method and the &quot;key&quot; parameter. The result would be something like &quot;Enter a valid FooApp version&quot;. The &quot;prompt&quot; parameter value will be stored in the &quot;message&quot; attribute of the App::Info::Request object passed to event handlers.</dd> 
<dt>callback</dt> 
<dd>Assuming a handler has collected a value for your unknown data point, it might make sense to validate the value. For example, if you prompt the user for a directory location, and the user enters one, it makes sense to ensure that the directory actually exists. The &quot;callback&quot; parameter allows you to do this. It is a code reference that takes the new value or values as its arguments, and returns true if the value is valid, and false if it is not. For the sake of convenience, the first argument to the callback code reference is also stored in $_ .This makes it easy to validate using functions or operators that, er, operate on $_ by default, but still allows you to get more information from @_ if necessary. For the directory example, a good callback might be &quot;sub { -d }&quot;. The &quot;callback&quot; parameter code reference will be stored in the &quot;callback&quot; attribute of the App::Info::Request object passed to event handlers.</dd> 
<dt>error</dt> 
<dd>The error parameter is the error message to display in the event that the &quot;callback&quot; code reference returns false. This message may then be used by the event handler to let the user know what went wrong with the data she entered. For example, if the unknown value was a directory, and the user entered a value that the &quot;callback&quot; identified as invalid, a message to display might be something like &quot;Invalid directory path&quot;. Note that if the &quot;error&quot; parameter is not provided, App::Info will supply the generic error message &quot;Invalid value&quot;. This value will be stored in the &quot;error&quot; attribute of the App::Info::Request object passed to event handlers.</dd>
</dl>
<p>This may be the event method you use most, as it should be called in every meta data method if you cannot provide the data needed by that method. It will typically be the last part of the method. Here's an example demonstrating each of the above arguments:</p>

<pre>  my $dir = $self-&gt;unknown( key      =&gt; 'lib_dir',
                            prompt   =&gt; &quot;Enter lib directory path&quot;,
                            callback =&gt; sub { -d },
                            error    =&gt; &quot;Not a directory&quot;);
</pre>
<p><i>confirm</i></p>

<pre>  my $val = $self-&gt;confirm(@params);
</pre>
<p>This method is very similar to &quot;unknown()&quot;, but serves a different purpose. Use this method for significant data points where you've found an appropriate value, but want to ensure it's really the correct value. A &quot;significant data point&quot; is usually a value essential for your class to collect meta data values. For example, you might need to locate an executable that you can then call to collect other data. In general, this will only happen once for an object -- during object construction -- but there may be cases in which it is needed more than that. But hopefully, once you've confirmed in the constructor that you've found what you need, you can use that information to collect the data needed by all of the meta data methods and can assume that they'll be right because that first, significant data point has been confirmed.</p>
<p>Other than where and how often to call &quot;confirm()&quot;, its use is quite similar to that of &quot;unknown()&quot;. Its parameters are as follows:</p>
<dl> 
<dt>key</dt> 
<dd>Same as for &quot;unknown()&quot;, a string that uniquely identifies the data point in your class, and ensures that the event is handled only once for a given key. The same value will be returned by subsequent calls to &quot;confirm()&quot; as was returned by the first call for a given key.</dd> 
<dt>prompt</dt> 
<dd>Same as for &quot;unknown()&quot;. Although &quot;confirm()&quot; is called to confirm a value, typically the prompt should request the relevant value, just as for &quot;unknown()&quot;. The difference is that the handler <i>should</i> use the &quot;value&quot; parameter as the default should the user not provide a value. The &quot;prompt&quot; parameter will be stored in the &quot;message&quot; attribute of the App::Info::Request object passed to event handlers.</dd> 
<dt>value</dt> 
<dd>The value to be confirmed. This is the value you've found, and it will be provided to the user as the default option when they're prompted for a new value. This value will be stored in the &quot;value&quot; attribute of the App::Info::Request object passed to event handlers.</dd> 
<dt>callback</dt> 
<dd>Same as for &quot;unknown()&quot;. Because the user can enter data to replace the default value provided via the &quot;value&quot; parameter, you might want to validate it. Use this code reference to do so. The callback will be stored in the &quot;callback&quot; attribute of the App::Info::Request object passed to event handlers.</dd> 
<dt>error</dt> 
<dd>Same as for &quot;unknown()&quot;: an error message to display in the event that a value entered by the user isn't validated by the &quot;callback&quot; code reference. This value will be stored in the &quot;error&quot; attribute of the App::Info::Request object passed to event handlers.</dd>
</dl>
<p>Here's an example usage demonstrating all of the above arguments:</p>

<pre>  my $exe = $self-&gt;confirm( key      =&gt; 'shell',
                            prompt   =&gt; 'Path to your shell?',
                            value    =&gt; '/bin/sh',
                            callback =&gt; sub { -x },
                            error    =&gt; 'Not an executable');
</pre> <h3>Event Examples</h3>
<p>Below I provide some examples demonstrating the use of the event methods. These are meant to emphasize the contexts in which it's appropriate to use them.</p>
<p>Let's start with the simplest, first. Let's say that to find the version number for an application, you need to search a file for the relevant data. Your App::Info concrete subclass might have a private method that handles this work, and this method is the appropriate place to use the &quot;info()&quot; and, if necessary, &quot;error()&quot; methods.</p>

<pre>  sub _find_version {
      my $self = shift;
      # Try to find the revelant file. We cover this method below.
      # Just return if we cant' find it.
      my $file = $self-&gt;_find_file('version.conf') or return;
      # Send a status message.
      $self-&gt;info(&quot;Searching '$file' file for version&quot;);
      # Search the file. $util is an App::Info::Util object.
      my $ver = $util-&gt;search_file($file, qr/^Version\s+(.*)$/);
      # Trigger an error message, if necessary. We really think we'll have the
      # value, but we have to cover our butts in the unlikely event that we're
      # wrong.
      $self-&gt;error(&quot;Unable to find version in file '$file'&quot;) unless $ver;
      # Return the version number.
      return $ver;
  }
</pre>
<p>Here we've used the &quot;info()&quot; method to display a status message to let the user know what we're doing. Then we used the &quot;error()&quot; method when something unexpected happened, which in this case was that we weren't able to find the version number in the file.</p>
<p>Note the &quot;_find_file()&quot; method we've thrown in. This might be a method that we call whenever we need to find a file that might be in one of a list of directories. This method, too, will be an appropriate place for an &quot;info()&quot; method call. But rather than call the &quot;error()&quot; method when the file can't be found, you might want to give an event handler a chance to supply that value for you. Use the &quot;unknown()&quot; method for a case such as this:</p>

<pre>  sub _find_file {
      my ($self, $file) = @_;
      # Send a status message.
      $self-&gt;info(&quot;Searching for '$file' file&quot;);
      # Look for the file. See App::Info:Utility for its interface.
      my @paths = qw(/usr/conf /etc/conf /foo/conf);
      my $found = $util-&gt;first_cat_path($file, @paths);
      # If we didn't find it, trigger an unknown event to
      # give a handler a chance to get the value.
      $found ||= $self-&gt;unknown( key      =&gt; &quot;file_$file&quot;,
                                 prompt   =&gt; &quot;Location of '$file' file?&quot;,
                                 callback =&gt; sub { -f },
                                 error    =&gt; &quot;Not a file&quot;);
      # Now return the file name, regardless of whether we found it or not.
      return $found;
  }
</pre>
<p>Note how in this method, we've tried to locate the file ourselves, but if we can't find it, we trigger an unknown event. This allows clients of our App::Info subclass to try to establish the value themselves by having an App::Info::Handler subclass handle the event. If a value is found by an App::Info::Handler subclass, it will be returned by &quot;unknown()&quot; and we can continue. But we can't assume that the unknown event will even be handled, and thus must expect that an unknown value may remain unknown. This is why the &quot;_find_version()&quot; method above simply returns if &quot;_find_file()&quot; doesn't return a file name; there's no point in searching through a file that doesn't exist.</p>
<p>Attentive readers may be left to wonder how to decide when to use &quot;error()&quot; and when to use &quot;unknown()&quot;. To a large extent, this decision must be based on one's own understanding of what's most appropriate. Nevertheless, I offer the following simple guidelines: Use &quot;error()&quot; when you expect something to work and then it just doesn't (as when a file exists and should contain the information you seek, but then doesn't). Use &quot;unknown()&quot; when you're less sure of your processes for finding the value, and also for any of the values that should be returned by any of the meta data object methods. And of course, &quot;error()&quot; would be more appropriate when you encounter an unexpected condition and don't think that it could be handled in any other way.</p>
<p>Now, more than likely, a method such &quot;_find_version()&quot; would be called by the &quot;version()&quot; method, which is a meta data method mandated by the App::Info abstract base class. This is an appropriate place to handle an unknown version value. Indeed, every one of your meta data methods should make use of the &quot;unknown()&quot; method. The &quot;version()&quot; method then should look something like this:</p>

<pre>  sub version {
      my $self = shift;
      unless (exists $self-&gt;{version}) {
          # Try to find the version number.
          $self-&gt;{version} = $self-&gt;_find_version ||
            $self-&gt;unknown( key    =&gt; 'version',
                            prompt =&gt; &quot;Enter the version number&quot;);
      }
      # Now return the version number.
      return $self-&gt;{version};
  }
</pre>
<p>Note how this method only tries to find the version number once. Any subsequent calls to &quot;version()&quot; will return the same value that was returned the first time it was called. Of course, thanks to the &quot;key&quot; parameter in the call to &quot;unknown()&quot;, we could have have tried to enumerate the version number every time, as &quot;unknown()&quot; will return the same value every time it is called (as, indeed, should &quot;_find_version()&quot;. But by checking for the &quot;version&quot; key in $self ourselves, we save some of the overhead.</p>
<p>But as I said before, every meta data method should make use of the &quot;unknown()&quot; method. Thus, the &quot;major()&quot; method might looks something like this:</p>

<pre>  sub major {
      my $self = shift;
      unless (exists $self-&gt;{major}) {
          # Try to get the major version from the full version number.
          ($self-&gt;{major}) = $self-&gt;version =~ /^(\d+)\./;
          # Handle an unknown value.
          $self-&gt;{major} = $self-&gt;unknown( key      =&gt; 'major',
                                           prompt   =&gt; &quot;Enter major version&quot;,
                                           callback =&gt; sub { /^\d+$/ },
                                           error    =&gt; &quot;Not a number&quot;)
            unless defined $self-&gt;{major};
      }
      return $self-&gt;{version};
  }
</pre>
<p>Finally, the &quot;confirm()&quot; method should be used to verify core pieces of data that significant numbers of other methods rely on. Typically such data are executables or configuration files from which will be drawn other meta data. Most often, such major data points will be sought in the object constructor. Here's an example:</p>

<pre>  sub new {
      # Construct the object so that handlers will work properly.
      my $self = shift-&gt;SUPER::new(@_);
      # Try to find the executable.
      $self-&gt;info(&quot;Searching for executable&quot;);
      if (my $exe = $util-&gt;first_exe('/bin/myapp', '/usr/bin/myapp')) {
          # Confirm it.
          $self-&gt;{exe} =
            $self-&gt;confirm( key      =&gt; 'binary',
                            prompt   =&gt; 'Path to your executable?',
                            value    =&gt; $exe,
                            callback =&gt; sub { -x },
                            error    =&gt; 'Not an executable');
      } else {
          # Handle an unknown value.
          $self-&gt;{exe} =
            $self-&gt;unknown( key      =&gt; 'binary',
                            prompt   =&gt; 'Path to your executable?',
                            callback =&gt; sub { -x },
                            error    =&gt; 'Not an executable');
      }
      # We're done.
      return $self;
  }
</pre>
<p>By now, most of what's going on here should be quite familiar. The use of the &quot;confirm()&quot; method is quite similar to that of &quot;unknown()&quot;. Really the only difference is that the value is known, but we need verification or a new value supplied if the value we found isn't correct. Such may be the case when multiple copies of the executable have been installed on the system, we found <i>/bin/myapp</i>, but the user may really be interested in <i>/usr/bin/myapp</i>. Thus the &quot;confirm()&quot; event gives the user the chance to change the value if the confirm event is handled.</p>
<p>The final thing to note about this constructor is the first line:</p>

<pre>  my $self = shift-&gt;SUPER::new(@_);
</pre>
<p>The first thing an App::Info subclass should do is execute this line to allow the super class to construct the object first. Doing so allows any event handling arguments to set up the event handlers, so that when we call &quot;confirm()&quot; or &quot;unknown()&quot; the event will be handled as the client expects.</p>
<p>If we needed our subclass constructor to take its own parameter argument, the approach is to specify the same &quot;key =&quot; $arg&gt; syntax as is used by App::Info's &quot;new()&quot; method. Say we wanted to allow clients of our App::Info subclass to pass in a list of alternate executable locations for us to search. Such an argument would most make sense as an array reference. So we specify that the key be &quot;alt_paths&quot; and allow the user to construct an object like this:</p>

<pre>  my $app = App::Info::Category::FooApp-&gt;new( alt_paths =&gt; \@paths );
</pre>
<p>This approach allows the super class constructor arguments to pass unmolested (as long as we use unique keys!):</p>

<pre>  my $app = App::Info::Category::FooApp-&gt;new( on_error  =&gt; \@handlers,
                                              alt_paths =&gt; \@paths );
</pre>
<p>Then, to retrieve these paths inside our &quot;new()&quot; constructor, all we need do is access them directly from the object:</p>

<pre>  my $self = shift-&gt;SUPER::new(@_);
  my $alt_paths = $self-&gt;{alt_paths};
</pre> <h3>Subclassing Guidelines</h3>
<p>To summarize, here are some guidelines for subclassing App::Info.</p>
<ul> <li>Always subclass an App::Info category subclass. This will help to keep the App::Info name space well-organized. New categories can be added as needed.</li> <li>When you create the &quot;new()&quot; constructor, always call &quot;SUPER::new(@_)&quot;. This ensures that the event handling methods methods defined by the App::Info base classes (e.g., &quot;error()&quot;) will work properly.</li> <li>Use a package-scoped lexical App::Info::Util object to carry out common tasks. If you find you're doing something over and over that's not already addressed by an App::Info::Util method, and you think that others might find your solution useful, consider submitting a patch to App::Info::Util to add the functionality you need. See App::Info::Util for complete documentation of its interface.</li> <li>Use the &quot;info()&quot; event triggering method to send messages to users of your subclass.</li> <li>Use the &quot;error()&quot; event triggering method to alert users of unexpected conditions. Fatal errors should still be fatal; use &quot;Carp::croak()&quot; to throw exceptions for fatal errors.</li> <li>Use the &quot;unknown()&quot; event triggering method when a meta data or other important value is unknown and you want to give any event handlers the chance to provide the data.</li> <li>Use the &quot;confirm()&quot; event triggering method when a core piece of data is known (such as the location of an executable in the &quot;new()&quot; constructor) and you need to make sure that you have the <i>correct</i> information.</li> <li>Be sure to implement <b>all</b> of the abstract methods defined by App::Info and by your category abstract base class -- even if they don't do anything. Doing so ensures that all App::Info subclasses share a common interface, and can, if necessary, be used without regard to subclass. Any method not implemented but called on an object will generate a fatal exception.</li>
</ul>
<p>Otherwise, have fun! There are a lot of software packages for which relevant information might be collected and aggregated into an App::Info concrete subclass (witness all of the Automake macros in the world!), and folks who are knowledgeable about particular software packages or categories of software are warmly invited to contribute. As more subclasses are implemented, it will make sense, I think, to create separate distributions based on category -- or even, when necessary, on a single software package. Broader categories can then be aggregated in Bundle distributions.</p>
<p>But I get ahead of myself...</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>The following classes define a few software package categories in which App::Info subclasses can be placed. Check them out for ideas on how to create new category subclasses.</p>
<dl> 
<dt>App::Info::HTTP</dt> 
 
<dt>App::Info::RDBMS</dt> 
 
<dt>App::Info::Lib</dt> 

</dl>
<p>The following classes implement the App::Info interface for various software packages. Check them out for examples of how to implement new App::Info concrete subclasses.</p>
<dl> 
<dt>App::Info::HTTPD::Apache</dt> 
 
<dt>App::Info::RDBMS::PostgreSQL</dt> 
 
<dt>App::Info::Lib::Expat</dt> 
 
<dt>App::Info::Lib::Iconv</dt> 

</dl>
<p>App::Info::Util provides utility methods for App::Info subclasses.</p>
<p>App::Info::Handler defines an interface for event handlers to subclass. Consult its documentation for information on creating custom event handlers.</p>
<p>The following classes implement the App::Info::Handler interface to offer some simple event handling. Check them out for examples of how to implement new App::Info::Handler subclasses.</p>
<dl> 
<dt>App::Info::Handler::Print</dt> 
 
<dt>App::Info::Handler::Carp</dt> 
 
<dt>App::Info::Handler::Prompt</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
