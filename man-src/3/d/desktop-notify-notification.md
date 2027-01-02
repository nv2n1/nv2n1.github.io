---
title: "Desktop::Notify::Notification(3)"
name: "desktop-notify-notification"
section: "3"
letter: "d"
url: "/docs/linux/man/3-desktop-notify-notification/"
description: "Desktop::Notify::Notification – a notification object for the desktop notifications framework"
---

<p>Desktop::Notify::Notification – a notification object for the desktop notifications framework</p> <h2>VERSION</h2>
<p>Version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    # $notify is an existing Desktop::Notify object
    my $note = $notify-&gt;create(summary =&gt; 'Rebuilding FooBar',
                               body =&gt; 'Progress: 10%');
    $note-&gt;show;
    
    ...
    
    # Update the notification later
    $note-&gt;body('Progress: 20%');
    $note-&gt;show;
    
    ...
    # Take it off the screen
    $note-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>Desktop notification objects are represented as objects of this class. They are created by a Desktop::Notify object. Displaying, closing, and modifying the notification is done by using methods in this class.</p> <h2>METHODS</h2> <h3>new $notify, %params</h3>
<p>This is called internally by Desktop::Notify to create a new notification object.</p> <h3>show</h3>
<p>Display the notification on the screen. If this notification had previously been shown and not closed yet, it will replace the existing notification.</p>
<p>Show can be called multiple times on the same notification, probably with attribute changes between calls, and later show calls will cause the server to seamlessly replace the existing notification.</p> <h3>close</h3>
<p>Close the notification if it is already being displayed.</p> <h2>ATTRIBUTES</h2>
<p>The following parameters can be set when creating the object or later modified using accessors (descriptions are from the specification at &lt;http://www.galago-project.org/specs/notification/0.9/x408.html&gt;)</p>
<dl> 
<dt>summary</dt> 
<dd>The summary text briefly describing the notification.</dd> 
<dt>body</dt> 
<dd>The optional detailed body text. Can be empty.</dd> 
<dt>actions</dt> 
<dd>Actions are sent over as a list of pairs. Each even element in the list (starting at index 0) represents the identifier for the action. Each odd element in the list is the localized string that will be displayed to the user. <p>A user-specified function to be called whenever an action is invoked can be specified with Desktop::Notify's action_callback method.</p> </dd> 
<dt>hints</dt> 
<dd>Optional hints that can be passed to the server from the client program.</dd> 
<dt>timeout</dt> 
<dd>The timeout time in milliseconds since the display of the notification at which the notification should automatically close. <p>If -1, the notification's expiration time is dependent on the notification server's settings, and may vary for the type of notification. If 0, never expire.</p> </dd>
</dl>
<p>The following extra parameters are included in the specification but not supported by Desktop::Notify at this time</p>
<dl> 
<dt>app_icon</dt> 
<dd>The optional program icon of the calling application.</dd>
</dl>
