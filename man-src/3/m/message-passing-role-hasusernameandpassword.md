---
title: "Message::Passing::Role::HasUsernameAndPassword(3)"
name: "message-passing-role-hasusernameandpassword"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-hasusernameandpassword/"
description: "Message::Passing::Role::HasUsernameAndPassword – common username and password attributes"
---

<p>Message::Passing::Role::HasUsernameAndPassword – common username and password attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Message::Passing::Output::MyOutput;
    use Moo;
    use namespace::clean -except =&gt; 'meta';
    with 'Message::Passing::Role::HasUsernameAndPassword';</code></pre><h2>METHODS</h2> <h3>username</h3>
<p>The username for a connection. Required, Str.</p> <h3>password</h3>
<p>The password for a connection. Required, Str.</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
