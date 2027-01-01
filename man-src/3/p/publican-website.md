---
title: "Publican::WebSite(3)"
name: "publican-website"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-website/"
description: "Publican::WebSite – Manage a documentation website"
---

<p>Publican::WebSite – Manage a documentation website</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican::WebSite;</code></pre><h2>DESCRIPTION</h2>
<p>Builds the static navgation content for a Publican Web Site.</p> <h2>INTERFACE</h2> <h3>new</h3>
<p>Create a Publican::WebSite object...</p> <h3>add_entry</h3>
<p>Add an entry to the current Publican::WebSite DB...</p>
<p>Returns number of rows added. Should be 1 for success, 0 for failure.</p> <h3>update_entry</h3>
<p>Update an existing entry in the current Publican::WebSite DB...</p>
<p>Returns number of rows added. Should be 1 for success, 0 for failure.</p> <h3>update_or_add_entry</h3>
<p>Update an existing entry if it esists, else create a new entry.</p> <h3>del_entry</h3>
<p>Delete an entry from the current Publican::WebSite DB...</p>
<p>Returns number of rows deleted. Should be 1 for success, 0 for failure.</p> <h3>get_entry_id</h3>
<p>Get the ID of a book from the Publican::WebSite DB.</p>
<p>Returns the ID or NULL.</p> <h3>get_hash_ref</h3>
<p>Returns a reference to a has of all books for the selected language.</p> <h3>get_lang_list</h3>
<p>Returns an array ref of distinct, sorted, languages.</p> <h3>regen_all_toc</h3>
<p>Update the toc html files for every language.</p> <h3>report</h3>
<p>Returns a string containing the current database statistics.</p> <h3>validate</h3>
<p>Validate the database entries against the RPM database.</p>
<p>TODO should also/instead compare entires aginst web site files?</p> <h3>v_sort</h3>
<p>Sort version strings in to correct order, handles X, X.Y, and X.Y.Z formats.</p> <h3>i_sort</h3>
<p>Sort strings case insensitvly.</p> <h3>toc_path</h3>
<p>Return the full toc path.</p> <h3>xml_dump</h3>
<p>Generate an XML dump, and a zip of the dump if required, of the Database.</p> <h3>search_string</h3>
<p>Returns a string for the web page search box.</p> <h3>lang_name</h3>
<p>Returns a string of the localise name for a language. e.g. fr-FR =&gt; Français</p> <h3>splash_pages</h3>
<p>Main function for generating splash pages for web 2 style.</p> <h3>write_books_index</h3>
<p>Writes an index page for a book for web 2 style.</p> <h3>write_language_index</h3>
<p>Writes an index page for a language for web 2 style.</p> <h3>write_product_index</h3>
<p>Writes an index page for a product for web 2 style.</p> <h3>write_product_menu</h3>
<p>Writes a menu page for a product for web 2 style.</p> <h3>write_version_index</h3>
<p>Writes an index page for a for web 2 style.</p> <h3>write_language_labels</h3>
<p>Writes a javascript file with an associative array of labels.</p> <h3>MigrateDB</h3>
<p>Migrate a website DataBase from Publican &lt; 3 to Publican 3.</p> <h3>insensitive_sort</h3>
<p>Sort strings in a case insensitive order.</p> <h3>version_sort</h3>
<p>Sort version strings in correct order. Handles X Vs X.Y Vs X.Y.Z.</p> <h3>get_splash</h3>
<p>Returns the splash page header as a HTML chunk.</p> <h3>site_params_as_docbook</h3>
<p>Returns the site paramaters as a docbook chunk, used for documeting options.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
