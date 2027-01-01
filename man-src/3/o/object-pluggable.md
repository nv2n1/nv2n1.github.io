---
title: "Object::Pluggable(3)"
name: "object-pluggable"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pluggable/"
description: "Object::Pluggable – A base class for creating plugin-enabled objects"
---

<p>Object::Pluggable – A base class for creating plugin-enabled objects</p> <h2>SYNOPSIS</h2>
<pre><code> # A simple POE Component that sends ping events to registered sessions
 # and plugins every second.
 {
     package SimplePoCo;
     use strict;
     use warnings;
     use base qw(Object::Pluggable);
     use POE;
     use Object::Pluggable::Constants qw(:ALL);
     sub spawn {
         my ($package, %opts) = @_;
         my $self = bless \%opts, $package;
         $self-&gt;_pluggable_init(
             prefix =&gt; 'simplepoco_',
             types  =&gt; [qw(EXAMPLE)],
             debug  =&gt; 1,
         );
         POE::Session-&gt;create(
             object_states =&gt; [
                 $self =&gt; { shutdown =&gt; '_shutdown' },
                 $self =&gt; [qw(_send_ping _start register unregister __send_event)],
             ],
         );
         return $self;
     }
     sub shutdown {
         my ($self) = @_;
         $poe_kernel-&gt;post($self-&gt;{session_id}, 'shutdown');
     }
     sub _pluggable_event {
         my ($self) = @_;
         $poe_kernel-&gt;post($self-&gt;{session_id}, '__send_event', @_);
     }
     sub _start {
         my ($kernel, $self) = @_[KERNEL, OBJECT];
         $self-&gt;{session_id} = $_[SESSION]-&gt;ID();
         if ($self-&gt;{alias}) {
             $kernel-&gt;alias_set($self-&gt;{alias});
         }
         else {
             $kernel-&gt;refcount_increment($self-&gt;{session_id}, __PACKAGE__);
         }
         $kernel-&gt;delay(_send_ping =&gt; $self-&gt;{time} || 300);
         return;
     }
     sub _shutdown {
          my ($kernel, $self) = @_[KERNEL, OBJECT];
          $self-&gt;_pluggable_destroy();
          $kernel-&gt;alarm_remove_all();
          $kernel-&gt;alias_remove($_) for $kernel-&gt;alias_list();
          $kernel-&gt;refcount_decrement($self-&gt;{session_id}, __PACKAGE__) if !$self-&gt;{alias};
          $kernel-&gt;refcount_decrement($_, __PACKAGE__) for keys %{ $self-&gt;{sessions} };
          return;
     }
     sub register {
         my ($kernel, $sender, $self) = @_[KERNEL, SENDER, OBJECT];
         my $sender_id = $sender-&gt;ID();
         $self-&gt;{sessions}-&gt;{$sender_id}++;
         if ($self-&gt;{sessions}-&gt;{$sender_id} == 1) { 
             $kernel-&gt;refcount_increment($sender_id, __PACKAGE__);
             $kernel-&gt;yield(__send_event =&gt; 'simplepoco_registered', $sender_id);
         }
         return;
     }
     sub unregister {
         my ($kernel, $sender, $self) = @_[KERNEL, SENDER, OBJECT];
         my $sender_id = $sender-&gt;ID();
         my $record = delete $self-&gt;{sessions}-&gt;{$sender_id};
         if ($record) {
             $kernel-&gt;refcount_decrement($sender_id, __PACKAGE__);
             $kernel-&gt;yield(__send_event =&gt; 'simplepoco_unregistered', $sender_id);
         }
         return;
     }
  
     sub __send_event {
         my ($kernel, $self, $event, @args) = @_[KERNEL, OBJECT, ARG0..$#_];
         return 1 if $self-&gt;_pluggable_process(EXAMPLE =&gt; $event, \@args) == PLUGIN_EAT_ALL;
         $kernel-&gt;post($_, $event, @args) for keys %{ $self-&gt;{sessions} };
     }
     sub _send_ping {
         my ($kernel, $self) = @_[KERNEL, OBJECT];
         $kernel-&gt;yield(__send_event =&gt; 'simplepoco_ping', 'Wake up sleepy');
         $kernel-&gt;delay(_send_ping =&gt; $self-&gt;{time} || 1);
         return;
     }
 }
 {
     package SimplePoCo::Plugin;
     use strict;
     use warnings;
     use Object::Pluggable::Constants qw(:ALL);
     sub new {
         my $package = shift;
         return bless { @_ }, $package;
     }
     sub plugin_register {
         my ($self, $pluggable) = splice @_, 0, 2;
         print "Plugin added\n";
         $pluggable-&gt;plugin_register($self, 'EXAMPLE', 'all');
         return 1;
     }
     sub plugin_unregister {
         print "Plugin removed\n";
         return 1;
     }
     sub EXAMPLE_ping {
         my ($self, $pluggable) = splice @_, 0, 2;
         my $text = ${ $_[0] };
         print "Plugin got '$text'\n";
         return PLUGIN_EAT_NONE;
     }
 }
 use strict;
 use warnings;
 use POE;
 my $pluggable = SimplePoCo-&gt;spawn(
     alias =&gt; 'pluggable',
     time  =&gt; 1,
 );
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [qw(_start simplepoco_registered simplepoco_ping)],
     ],
 );
 $poe_kernel-&gt;run();
 sub _start {
     my $kernel = $_[KERNEL];
     $kernel-&gt;post(pluggable =&gt; 'register');
     return;
 }
 sub simplepoco_registered {
     print "Main program registered for events\n";
     my $plugin = SimplePoCo::Plugin-&gt;new();
     $pluggable-&gt;plugin_add('TestPlugin', $plugin);
     return;
 }
 sub simplepoco_ping {
     my ($heap, $text) = @_[HEAP, ARG0];
     print "Main program got '$text'\n";
     $heap-&gt;{got_ping}++;
     $pluggable-&gt;shutdown() if $heap-&gt;{got_ping} == 3;
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Object::Pluggable is a base class for creating plugin enabled objects. It is a generic port of POE::Component::IRC's plugin system.</p>
<p>If your object dispatches events to listeners, then Object::Pluggable may be a good fit for you.</p>
<p>Basic use would involve subclassing Object::Pluggable, then overriding &quot;_pluggable_event()&quot; and inserting &quot;_pluggable_process()&quot; wherever you dispatch events from.</p>
<p>Users of your object can then load plugins using the plugin methods provided to handle events generated by the object.</p>
<p>You may also use plugin style handlers within your object as &quot;_pluggable_process()&quot; will attempt to process any events with local method calls first. The return value of these handlers has the same significance as the return value of 'normal' plugin handlers.</p> <h2>PRIVATE METHODS</h2>
<p>Subclassing Object::Pluggable gives your object the following 'private' methods:</p> <h3>&quot;_pluggable_init&quot;</h3>
<p>This should be called on your object after initialisation, but before you want to start processing plugins. It accepts a number of argument/value pairs:</p>

<pre> 'types', an arrayref of the types of events that your poco will support,
          OR a hashref with the event types as keys and their abbreviations
          (used as plugin event method prefixes) as values. This argument is
          mandatory.
 'prefix', the prefix for your events (default: 'pluggable_');
 'reg_prefix', the prefix for the register()/unregister() plugin methods 
               (default: 'plugin_');
 'debug', a boolean, if true, will cause a warning to be printed every time a
          plugin call fails.
</pre>
<p>Notes: 'prefix' should probably end with a '_'. The types specify the prefixes for plugin handlers. You can specify as many different types as you require.</p> <h3>&quot;_pluggable_destroy&quot;</h3>
<p>This should be called from any shutdown handler that your poco has. The method unloads any loaded plugins.</p> <h3>&quot;_pluggable_process&quot;</h3>
<p>This should be called before events are dispatched to interested sessions. This gives pluggable a chance to discard events if requested to by a plugin.</p>
<p>The first argument is a type, as specified to &quot;_pluggable_init()&quot;.</p>

<pre> sub _dispatch {
     my ($self, $event, $type, @args) = @_;
     # stuff
     my $type = ...
     return 1 if $self-&gt;_pluggable_process($type, $event, \@args)) == PLUGIN_EAT_ALL;
     # dispatch event to interested sessions.
 }
</pre>
<p>A reference to the argument array is passed. This allows the plugin system to mangle the arguments or even add new ones.</p> <h3>&quot;_pluggable_event&quot;</h3>
<p>This method should be overridden in your class so that pipeline can dispatch events through your event dispatcher. Pipeline sends a prefixed 'plugin_add' and 'plugin_del' event whenever plugins are added or removed, respectively. A prefixed 'plugin_error' event will be sent if a plugin a) raises an exception, b) fails to return a true value from its register/unregister methods, or c) fails to return a valid EAT constant from a handler.</p>

<pre> sub _pluggable_event {
     my $self = shift;
     $poe_kernel-&gt;post($self-&gt;{session_id}, '__send_event', @_);
 }
</pre>
<p>There is an example of this in the SYNOPSIS.</p> <h2>PUBLIC METHODS</h2>
<p>Subclassing Object::Pluggable gives your object the following public methods:</p> <h3>&quot;pipeline&quot;</h3>
<p>Returns the Object::Pluggable::Pipeline object.</p> <h3>&quot;plugin_add&quot;</h3>
<p>Accepts two arguments:</p>

<pre> The alias for the plugin
 The actual plugin object
 Any number of extra arguments
</pre>
<p>The alias is there for the user to refer to it, as it is possible to have multiple plugins of the same kind active in one Object::Pluggable object.</p>
<p>This method goes through the pipeline's &quot;push()&quot; method, which will call &quot;$plugin-&gt;plugin_register($pluggable, @args)&quot;.</p>
<p>Returns the number of plugins now in the pipeline if plugin was initialized, &quot;undef&quot;/an empty list if not.</p> <h3>&quot;plugin_del&quot;</h3>
<p>Accepts the following arguments:</p>

<pre> The alias for the plugin or the plugin object itself
 Any number of extra arguments
</pre>
<p>This method goes through the pipeline's &quot;remove()&quot; method, which will call &quot;$plugin-&gt;plugin_unregister($pluggable, @args)&quot;.</p>
<p>Returns the plugin object if the plugin was removed, &quot;undef&quot;/an empty list if not.</p> <h3>&quot;plugin_get&quot;</h3>
<p>Accepts the following arguments:</p>

<pre> The alias for the plugin
</pre>
<p>This method goes through the pipeline's &quot;get()&quot; method.</p>
<p>Returns the plugin object if it was found, &quot;undef&quot;/an empty list if not.</p> <h3>&quot;plugin_list&quot;</h3>
<p>Takes no arguments.</p>
<p>Returns a hashref of plugin objects, keyed on alias, or an empty list if there are no plugins loaded.</p> <h3>&quot;plugin_order&quot;</h3>
<p>Takes no arguments.</p>
<p>Returns an arrayref of plugin objects, in the order which they are encountered in the pipeline.</p> <h3>&quot;plugin_register&quot;</h3>
<p>Accepts the following arguments:</p>

<pre> The plugin object
 The type of the hook (the hook types are specified with _pluggable_init()'s 'types')
 The event name[s] to watch
</pre>
<p>The event names can be as many as possible, or an arrayref. They correspond to the prefixed events and naturally, arbitrary events too.</p>
<p>You do not need to supply events with the prefix in front of them, just the names.</p>
<p>It is possible to register for all events by specifying 'all' as an event.</p>
<p>Returns 1 if everything checked out fine, &quot;undef&quot;/an empty list if something is seriously wrong.</p> <h3>&quot;plugin_unregister&quot;</h3>
<p>Accepts the following arguments:</p>

<pre> The plugin object
 The type of the hook (the hook types are specified with _pluggable_init()'s 'types')
 The event name[s] to unwatch
</pre>
<p>The event names can be as many as possible, or an arrayref. They correspond to the prefixed events and naturally, arbitrary events too.</p>
<p>You do not need to supply events with the prefix in front of them, just the names.</p>
<p>It is possible to register for all events by specifying 'all' as an event.</p>
<p>Returns 1 if all the event name[s] was unregistered, undef if some was not found.</p> <h2>PLUGINS</h2>
<p>The basic anatomy of a pluggable plugin is:</p>

<pre> # Import the constants, of course you could provide your own 
 # constants as long as they map correctly.
 use Object::Pluggable::Constants qw( :ALL );
 # Our constructor
 sub new {
     ...
 }
 # Required entry point for pluggable plugins
 sub plugin_register {
     my($self, $pluggable) = @_;
     # Register events we are interested in
     $pluggable-&gt;plugin_register($self, 'SERVER', qw(something whatever));
     # Return success
     return 1;
 }
 # Required exit point for pluggable
 sub plugin_unregister {
     my($self, $pluggable) = @_;
     # Pluggable will automatically unregister events for the plugin
     # Do some cleanup...
     # Return success
     return 1;
 }
 sub _default {
     my($self, $pluggable, $event) = splice @_, 0, 3;
     print &quot;Default called for $event\n&quot;;
     # Return an exit code
     return PLUGIN_EAT_NONE;
 }
</pre>
<p>As shown in the example above, a plugin's &quot;_default&quot; subroutine (if present) is called if the plugin receives an event for which it has no handler.</p>
<p>The special exit code CONSTANTS are documented in Object::Pluggable::Constants. You could provide your own as long as the values match up, though.</p> <h2>TODO</h2>
<p>Better documentation &gt;:]</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>LICENSE</h2>
<p>Copyright &quot;(c)&quot; Chris Williams, Apocalypse, Hinrik Örn Sigurðsson and Jeff Pinyan</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>KUDOS</h2>
<p>APOCAL for writing the original POE::Component::IRC plugin system.</p>
<p>japhy for writing POE::Component::IRC::Pipeline which improved on it.</p>
<p>All the happy chappies who have contributed to POE::Component::IRC over the years (yes, it has been years) refining and tweaking the plugin system.</p>
<p>The initial idea was heavily borrowed from X-Chat, BIG thanks go out to the genius that came up with the EAT_* system :)</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>Object::Pluggable::Pipeline</p>
<p>Both POE::Component::Client::NNTP and POE::Component::Server::NNTP use this module as a base, examination of their source may yield further understanding.</p>
