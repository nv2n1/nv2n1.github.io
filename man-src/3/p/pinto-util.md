---
title: "Pinto::Util(3)"
name: "pinto-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-util/"
description: "Pinto::Util – Static utility functions for Pinto"
---

<p>Pinto::Util – Static utility functions for Pinto</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>DESCRIPTION</h2>
<p>This is a private module for internal use only. There is nothing for you to see here (yet). All API documentation is purely for my own reference.</p> <h2>FUNCTIONS</h2> <h3>throw($message)</h3> <h3>throw($exception_object)</h3>
<p>Throws a Pinto::Exception with the given message. If given a reference to a Pinto::Exception object, then it just throws it again.</p> <h3>debug( $message )</h3> <h3>debug( sub {...} )</h3>
<p>Writes the message on STDERR if the &quot;PINTO_DEBUG&quot; environment variable is true. If the argument is a subroutine, it will be invoked and its output will be written instead. Always returns true.</p> <h3>whine( $message )</h3>
<p>Just calls <b>warn()</b>, but always appends the newline so that line numbers are suppressed.</p> <h3>author_dir( @base, $author )</h3>
<p>Given the name of an $author, returns the directory where the distributions for that author belong (as a Path::Class::Dir). The optional @base can be a series of Path::Class:Dir or path parts (as strings). If @base is given, it will be prepended to the directory that is returned.</p> <h3>itis( $var, $class )</h3>
<p>Asserts whether var is a blessed reference and is an instance of the $class.</p> <h3>parse_dist_path( $path )</h3>
<p>Parses a path like the ones you would see in a full URI to a distribution in a CPAN repository, or the URI fragment you would see in a CPAN index. Returns the author and file name of the distribution. Subdirectories between the author name and the file name are discarded.</p> <h3>isa_perl( $path_or_uri )</h3>
<p>Return true if $path_or_uri appears to point to a release of perl itself. This is based on some file naming patterns that I've seen in the wild. It may not be completely accurate.</p> <h3>mtime( $file )</h3>
<p>Returns the last modification time (in epoch seconds) for the &quot;file&quot;. The argument is required and the file must exist or an exception will be thrown.</p> <h3>md5( $file )</h3>
<p>Returns the &quot;MD-5&quot; digest (as a hex string) for the $file. The argument is required and the file must exist on an exception will be thrown.</p> <h3>sha256( $file )</h3>
<p>Returns the &quot;SHA-256&quot; digest (as a hex string) for the $file. The argument is required and the file must exist on an exception will be thrown.</p> <h3>validate_property_name( $prop_name )</h3>
<p>Throws an exception if the property name is invalid. Currently, property names must be alphanumeric plus any underscores or hyphens.</p> <h3>validate_stack_name( $stack_name )</h3>
<p>Throws an exception if the stack name is invalid. Currently, stack names must be alphanumeric plus underscores or hyphens.</p> <h3><b>current_utc_time()</b></h3>
<p>Returns the current time (in epoch seconds) unless the current time has been overridden by $Pinto::Globals::current_utc_time.</p> <h3><b>current_time_offset()</b></h3>
<p>Returns the offset between current UTC time and the local time in seconds, unless overridden by $Pinto::Globals::current_time_offset. The &quot;current_time&quot; function is used to determine the current UTC time.</p> <h3><b>current_username()</b></h3>
<p>Returns the username of the current user unless it has been overridden by $Pinto::Globals::current_username. The username can be defined through a number of environment variables. Throws an exception if no username can be determined.</p> <h3><b>current_author_id()</b></h3>
<p>Returns the author id of the current user unless it has been overridden by $Pinto::Globals::current_author_id. The author id can be defined through environment variables. Otherwise it defaults to the upper-case form of the &quot;current_username&quot;. And since PAUSE only allows letters and numbers in the author id, then we remove all of those from the &quot;current_username&quot; too.</p> <h3><b>is_interactive()</b></h3>
<p>Returns true if the process is connected to an interactive terminal (i.e. a keyboard &amp; screen) unless it has been overridden by $Pinto::Globals::is_interactive.</p> <h3>interpolate($string)</h3>
<p>Performs interpolation on a literal string. The string should not include anything that looks like a variable. Only metacharacters (like \n) will be interpolated correctly.</p> <h3>trim_text($string)</h3>
<p>Returns the string with all leading and trailing whitespace removed.</p> <h3>title_text($string)</h3>
<p>Returns all the characters in $string before the first newline. If there is no newline, returns the entire $string.</p> <h3>body_text($string)</h3>
<p>Returns all the characters in $string after the first newline. If there is no newline, returns an empty string.</p> <h3>truncate_text($string, $length, $elipses)</h3>
<p>Truncates the $string and appends $elipses if the $string is longer than $length characters. $elipses defaults to '...' if not specified.</p> <h3>decamelize($string)</h3>
<p>Returns the string forced to lower case and words separated by underscores. For example &quot;FooBar&quot; becomes &quot;foo_bar&quot;.</p> <h3>indent_text($string, $n)</h3>
<p>Returns a copy of $string with each line indented by $n spaces. In other words, it puts &quot;4n&quot; spaces immediately after each newline in $string. The original $string is not modified.</p> <h3>mksymlink($from =&gt; $to)</h3>
<p>Creates a symlink between the two files. No checks are performed to see if either path is valid or already exists. Throws an exception if the operation fails or is not supported.</p> <h3>is_system_prop($string)</h3>
<p>Returns true if $string is the name of a system property.</p> <h3><b>uuid()</b></h3>
<p>Returns a UUID as a string. Currently, the UUID is derived from random numbers.</p> <h3><b>user_palette()</b></h3>
<p>Returns a reference to an array containing the names of the colors pinto can use. This can be influenced by setting the &quot;PINTO_PALETTE&quot; environment variable.</p> <h3>is_blank($string)</h3>
<p>Returns true if the string is undefined, empty, or contains only whitespace.</p> <h3>is_not_blank($string)</h3>
<p>Returns true if the string contains any non-whitespace characters.</p> <h3>mask_uri_passwords($string)</h3>
<p>Masks the parts the string that look like a password embedded in an http or https URI. For example, &quot;http://joe:secret@foo.com&quot; would return &quot;http://joe:*password*@foo.com&quot;</p> <h3>is_remote_repo {</h3>
<p>Returns true if the argument looks like a URI to a remote repository</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
