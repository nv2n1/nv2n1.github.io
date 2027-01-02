---
title: "Desktop::Notify(3)"
name: "desktop-notify"
section: "3"
letter: "d"
url: "/docs/linux/man/3-desktop-notify/"
description: "Desktop::Notify – Communicate with the Desktop Notifications framework"
---

<p>Desktop::Notify – Communicate with the Desktop Notifications framework</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>    use Desktop::Notify;
    
    # Open a connection to the notification daemon
    my $notify = Desktop::Notify-&gt;new();
    
    # Create a notification to display
    my $notification = $notify-&gt;create(summary =&gt; 'Desktop::Notify',
                                       body =&gt; 'Hello, world!',
                                       timeout =&gt; 5000);
    
    # Display the notification
    $notification-&gt;show();
    
    # Close the notification later
    $notification-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface to the Desktop Notifications framework.</p>
<p>The framework allows applications to display pop-up notifications on an X desktop. This is implemented with two components: a daemon that displays the notifications, and a client library used by applications to send notifications to the daemon. These components communicate through the DBus message bus protocol.</p>
<p>More information is available from &lt;http://trac.galago-project.org/wiki/DesktopNotifications&gt;</p>
<p>This module serves the same purpose as &quot;libnotify&quot;, in an object-oriented Perl interface. It is not, however, an interface to &quot;libnotify&quot; itself, but a separate implementation of the specification using Net::DBus.</p> <h2>METHODS</h2> <h3>new %opts</h3>
<p>Connect to the notification daemon. %opts can include the following options:</p>
<dl> 
<dt>app_name</dt> 
<dd>The application name to use for notifications. Default is basename($0)</dd> 
<dt>app_icon</dt> 
<dd>Path to an image to use for notification icons.</dd> 
<dt>bus</dt> 
<dd>The Net::DBus message bus to use. Default is to call Net::DBus-&gt;session, which is usually where notification-daemon can be reached.</dd> 
<dt>service</dt> 
<dd>The DBus service name of the daemon. Default is <i>org.freedesktop.Notifications</i>.</dd> 
<dt>objpath</dt> 
<dd>The path to the notifications DBus object. Default is <i>/org/freedesktop/Notifications</i>.</dd> 
<dt>objiface</dt> 
<dd>The DBus interface to access the notifications object as. Default is <i>org.freedesktop.Notifications</i>.</dd>
</dl> <h3>create %params</h3>
<p>Creates a new notification object that can be displayed later. This will return a Desktop::Notify::Notification object; see that module for information about using it.</p> <h3>close_callback $coderef</h3>
<p>Sets a user-specified function to be called whenever a notification is closed. It will be called with one argument, which is the Notification object that was just closed.</p> <h3>action_callback $coderef</h3>
<p>Sets a user-specified function to be called whenever an action is invoked. It will be called with two arguments, which are the Notification object on which an action was invoked, and the key of the action invoked.</p> <h2>AUTHOR</h2>
<p>Stephen Cavilia, &quot;&lt;sac at atomicradi.us&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Net::DBus</p>
<p>&lt;http://www.galago-project.org/specs/notification/index.php&gt;</p>
<p>&lt;http://www.galago-project.org/downloads.php&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-desktop-notify at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Desktop-Notify&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Desktop::Notify
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Desktop-Notify&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Desktop-Notify&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Desktop-Notify&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Desktop-Notify&gt;</p> </li>
</ul>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Stephen Cavilia, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
