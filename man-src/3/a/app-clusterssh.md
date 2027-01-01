---
title: "App::ClusterSSH(3)"
name: "app-clusterssh"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh/"
description: "There is nothing in this module for public consumption. See documentation for cssh, crsh, ctel, ccon, or cscp instead."
---

<p>There is nothing in this module for public consumption. See documentation for cssh, crsh, ctel, ccon, or cscp instead.</p><h2>DESCRIPTION</h2>
<p>This is the core for App::ClusterSSH. You should probably look at cssh instead.</p> <h2>SUBROUTINES/METHODS</h2>
<p>These methods are listed here to tidy up Pod::Coverage test reports but will most likely be moved into other modules. There are some notes within the code until this time.</p>
<dl> 
<dt>REAPER</dt> 
 
<dt>add_host_by_name</dt> 
 
<dt>add_option</dt> 
 
<dt>build_hosts_menu</dt> 
 
<dt>capture_map_events</dt> 
 
<dt>capture_terminal</dt> 
 
<dt>change_main_window_title</dt> 
 
<dt>close_inactive_sessions</dt> 
 
<dt>config</dt> 
 
<dt>helper</dt> 
 
<dt>cluster</dt> 
 
<dt>create_menubar</dt> 
 
<dt>create_windows</dt> 
 
<dt>dump_config</dt> 
 
<dt>getopts</dt> 
 
<dt>list_tags</dt> 
 
<dt>evaluate_commands</dt> 
 
<dt>exit_prog</dt> 
 
<dt>get_clusters</dt> 
 
<dt>get_font_size</dt> 
 
<dt>get_keycode_state</dt> 
 
<dt>key_event</dt> 
 
<dt>load_config_defaults</dt> 
 
<dt>load_configfile</dt> 
 
<dt>load_keyboard_map</dt> 
 
<dt>new</dt> 
 
<dt>open_client_windows</dt> 
 
<dt>options</dt> 
 
<dt>parse_config_file</dt> 
 
<dt>pick_color</dt> 
 
<dt>populate_send_menu</dt> 
 
<dt>populate_send_menu_entries_from_xml</dt> 
 
<dt>re_add_closed_sessions</dt> 
 
<dt>remove_repeated_servers</dt> 
 
<dt>resolve_names</dt> 
 
<dt>slash_slash_equal</dt> 
<dd>An implementation of the //= operator that works on older Perls. slash_slash_equal($a, 0) is equivalent to $a //= 0</dd> 
<dt>retile_hosts</dt> 
 
<dt>run</dt> 
 
<dt>send_resizemove</dt> 
 
<dt>send_text</dt> 
 
<dt>send_text_to_all_servers</dt> 
 
<dt>set_all_active</dt> 
 
<dt>set_half_inactive</dt> 
 
<dt>setup_repeat</dt> 
 
<dt>send_variable_text_to_all_servers</dt> 
 
<dt>show_console</dt> 
 
<dt>show_history</dt> 
 
<dt>substitute_macros</dt> 
 
<dt>terminate_host</dt> 
 
<dt>toggle_active_state</dt> 
 
<dt>update_display_text</dt> 
 
<dt>window</dt> 
<dd>Method to access associated window module</dd> 
<dt>write_default_user_config</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests via &lt;https://github.com/duncs/clusterssh/issues&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc App::ClusterSSH
</pre>
<p>You can also look for information at:</p>
<ul> <li>Github issue tracker <p>&lt;https://github.com/duncs/clusterssh/issues&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/App-ClusterSSH&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/App-ClusterSSH&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/App-ClusterSSH/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Please see the THANKS file from the original distribution.</p>
