---
title: "POE::Component::IRC::Cookbook::Gtk2(3)"
name: "poe-component-irc-cookbook-gtk2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-gtk2/"
description: "POE::Component::IRC::Cookbook::Gtk2 – An IRC client with a Gtk2 interface"
---

<p>POE::Component::IRC::Cookbook::Gtk2 – An IRC client with a Gtk2 interface</p> <h2>SYNOPSIS</h2>
<pre><code>This example uses Gtk2 and POE::Loop::Glib to present an event-driven GUI to the user.</code></pre><h2>DESCRIPTION</h2>
<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use Gtk2 -init;
 use Gtk2::SimpleList;
 use IRC::Utils qw(parse_user strip_color strip_formatting decode_irc);
 use POE qw(Loop::Glib Component::IRC::State Component::IRC::Plugin::Connector);
 my $channel = &quot;#IRC.pm-test&quot;;
 my $irc = POE::Component::IRC::State-&gt;spawn(
     nick         =&gt; 'gtk-example',
     server       =&gt; 'irc.perl.org',
     port         =&gt; 6667,
     ircname      =&gt; 'Testing',
     debug        =&gt; 1,
     plugin_debug =&gt; 1,
 ) or die &quot;Oh noooo! $!&quot;;
 POE::Session-&gt;create(
     package_states =&gt; [
         (__PACKAGE__) =&gt; [qw(
             _start
             ui_start
             ui_input
             ui_menu_quit
             ui_about
             ui_about_ok
             irc_start
             irc_001
             irc_public
             irc_notice
             irc_chan_sync
             irc_nick_sync
             irc_join
             irc_msg
             irc_433
         )],
     ],
 );
 $poe_kernel-&gt;run();
 my $messages;
 my $buffer;
 my $input;
 my $nicks;
 my $window;
 sub _start {
     $_[KERNEL]-&gt;yield('ui_start');
     $_[KERNEL]-&gt;yield('irc_start');
 }
 sub ui_start {
     my ($kernel, $session, $heap) = @_[KERNEL, SESSION, HEAP];
     my $window = Gtk2::Window-&gt;new(&quot;toplevel&quot;);
     $heap-&gt;{main_window} = $window;
     $kernel-&gt;signal_ui_destroy($heap-&gt;{main_window});
     $heap-&gt;{main_window}-&gt;set_size_request(640, 480);
     my $box = Gtk2::VBox-&gt;new(0, 0);
     my $menu_file = Gtk2::Menu-&gt;new();
     my $menu_quit = Gtk2::MenuItem-&gt;new('_Exit');
     $menu_quit-&gt;signal_connect(activate =&gt; $session-&gt;postback('ui_menu_quit'));
     $menu_file-&gt;append($menu_quit);
     my $menu_help = Gtk2::Menu-&gt;new();
     my $menu_about = Gtk2::MenuItem-&gt;new('_About');
     $menu_about-&gt;signal_connect(activate =&gt; $session-&gt;postback('ui_about'));
     $menu_help-&gt;append($menu_about);
     my $menu_item_file = Gtk2::MenuItem-&gt;new('_Program');
     my $menu_item_help = Gtk2::MenuItem-&gt;new('_Help');
     $menu_item_file-&gt;set_submenu($menu_file);
     $menu_item_help-&gt;set_submenu($menu_help);
     my $menu_bar = Gtk2::MenuBar-&gt;new();
     $menu_bar-&gt;append($menu_item_file);
     $menu_bar-&gt;append($menu_item_help);
     $box-&gt;pack_start($menu_bar, 0, 0, 0);
     $heap-&gt;{main_window}-&gt;add($box);
     my $hbox = Gtk2::HBox-&gt;new(0, 0);
     $box-&gt;pack_start($hbox, 1, 1, 0);
     $nicks = Gtk2::SimpleList-&gt;new('nickname', 'text');
     $nicks-&gt;set_headers_visible(0);
     $nicks-&gt;set_size_request(120, -1);
     $messages = Gtk2::TextView-&gt;new();
     $messages-&gt;set_editable(0);
     $messages-&gt;set_size_request(600, -1);
     $hbox-&gt;pack_start($messages, 1, 1, 0);
     $hbox-&gt;pack_start(Gtk2::VSeparator-&gt;new(), 0, 1, 4);
     $hbox-&gt;pack_start($nicks, 1, 1, 0);
     $messages-&gt;set_cursor_visible(0);
     $buffer = Gtk2::TextBuffer-&gt;new();
     my $blue  = $buffer-&gt;create_tag(&quot;fg_blue&quot;, foreground =&gt; &quot;blue&quot;);
     my $yellow = $buffer-&gt;create_tag(&quot;fg_yellow&quot;, foreground =&gt; &quot;yellow&quot;);
     my $orange = $buffer-&gt;create_tag(&quot;fg_orange&quot;, foreground =&gt; &quot;orange&quot;);
     my $pink   = $buffer-&gt;create_tag(&quot;fg_pink&quot;, foreground =&gt; &quot;pink&quot;);
     my $red    = $buffer-&gt;create_tag(&quot;fg_red&quot;, foreground =&gt; &quot;red&quot;);
     $messages-&gt;set_buffer($buffer);
     my $label = Gtk2::Label-&gt;new(&quot;Counter&quot;);
     $heap-&gt;{counter}       = 0;
     $heap-&gt;{counter_label} = Gtk2::Label-&gt;new($heap-&gt;{counter});
     $input = Gtk2::Entry-&gt;new;
     $box-&gt;pack_start($input, 0, 0, 4);
     $heap-&gt;{main_window}-&gt;show_all();
     $input-&gt;grab_focus();
     $input-&gt;signal_connect(activate =&gt; $session-&gt;postback('ui_input'));
 }
 sub push_buffer {
     my ($start, $end) = $buffer-&gt;get_bounds();
     my $text = strip_color(strip_formatting($_[0]));
     shift;
     $buffer-&gt;insert_with_tags_by_name($end, $text, @_);
     $messages-&gt;scroll_to_iter($end,0, 0, 0, 0);
 }
 sub ui_about {
     my $session = $_[SESSION];
     my $dialog = Gtk2::MessageDialog-&gt;new(
         $window,
         'destroy-with-parent',
         'info',
         'ok',
         &quot;POE::Component::IRC with Gtk2 example\nAuthor: Damian Kaczmarek&quot;
     );
     $dialog-&gt;signal_connect(response =&gt; $session-&gt;postback('ui_about_ok'));
     $dialog-&gt;show();
 }
 sub ui_input {
     my ($self, $response) = @{ $_[ARG1] };
     my $input = $self-&gt;get_text();
     return if $input eq &quot;&quot;;
     if (my ($target, $msg) = $input =~ /^\/msg (\S+) (.*)$/) {
         $irc-&gt;yield(privmsg =&gt; $target, $msg);
         push_buffer(&quot;-&gt; $target -&gt; $msg\n&quot;, &quot;fg_red&quot;);
     }
     else {
         $irc-&gt;yield(privmsg =&gt; $channel, $input);
         push_buffer('&lt;'.$irc-&gt;nick_name().&quot;&gt; $input\n&quot;);
     }
     $self-&gt;set_text(&quot;&quot;);
 }
 sub ui_about_ok {
     my ($dialog, $response) = @{ $_[ARG1] };
     $dialog-&gt;destroy;
 }
 sub ui_menu_quit {
     $_[HEAP]{main_window}-&gt;destroy();
 }
 sub irc_start {
     $irc-&gt;plugin_add('Connector', POE::Component::IRC::Plugin::Connector-&gt;new());
     $irc-&gt;yield(register =&gt; 'all');
     $irc-&gt;yield('connect' );
 }
 sub irc_msg {
     my ($user, $recipients, $text) = @_[ARG0..ARG2];
     my $nick = parse_user($user);
     push_buffer(&quot;PRIV &lt;$nick&gt; $text\n&quot;, &quot;fg_red&quot;);
 }
 sub irc_join {
     my ($user, $channel) = (@_[ARG0..ARG1]);
     my ($nick, $username, $host) = parse_user($user);
     push_buffer(&quot;$nick ($host) joined $channel\n&quot;, &quot;fg_pink&quot;);
 }
 sub irc_chan_sync {
     @{$nicks-&gt;{data}} = map { [$_] } $irc-&gt;channel_list($channel);
     push_buffer(&quot;Synchronized to $channel!\n&quot;);
 }
 sub irc_nick_sync {
     @{$nicks-&gt;{data}} = map { [$_] } $irc-&gt;channel_list($channel);
 }
 sub irc_001 {
     push_buffer(&quot;Connected to IRC server!\n&quot;);
     $irc-&gt;yield(join =&gt; $channel);
 }
 sub irc_notice {
     my ($user, $recipients, $text) = @_[ARG0..ARG2];
     my $nick = parse_user($user);
     $text = decode_irc($text);
     push_buffer(&quot;$nick : $text\n&quot;, &quot;fg_orange&quot;);
 }
 sub irc_public {
     my ($user, $where, $what) = @_[ARG0 .. ARG2];
     my $nick = parse_user($user);
     $what = decode_irc($what);
     push_buffer(&quot;&lt;$nick&gt; $what\n&quot;);
 }
 sub irc_433 {
     my $new_nick = $irc-&gt;nick_name() . &quot;_&quot;;
     $irc-&gt;yield(nick =&gt; $new_nick);
     push_buffer(&quot;433 Nick taken ... changing to $new_nick\n&quot;, &quot;fg_orange&quot;);
 }
</pre> <h2>AUTHOR</h2>
<p>Damian Kaczmarek</p>
