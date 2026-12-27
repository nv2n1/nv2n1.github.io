---
title: "Git(3)"
name: "git"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git/"
description: "Git – Perl interface to the Git version control system"
---

<p>Git – Perl interface to the Git version control system</p> <h2>SYNOPSIS</h2>
<pre><code>  use Git;
  my $version = Git::command_oneline('version');
  git_cmd_try { Git::command_noisy('update-server-info') }
              '%s failed w/ code %d';
  my $repo = Git-&gt;repository (Directory =&gt; '/srv/git/cogito.git');
  my @revs = $repo-&gt;command('rev-list', '--since=last monday', '--all');
  my ($fh, $c) = $repo-&gt;command_output_pipe('rev-list', '--since=last monday', '--all');
  my $lastrev = &lt;$fh&gt;; chomp $lastrev;
  $repo-&gt;command_close_pipe($fh, $c);
  my $lastrev = $repo-&gt;command_oneline( [ 'rev-list', '--all' ],
                                        STDERR =&gt; 0 );
  my $sha1 = $repo-&gt;hash_and_insert_object('file.txt');
  my $tempfile = tempfile();
  my $size = $repo-&gt;cat_blob($sha1, $tempfile);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Perl scripts easy way to interface the Git version control system. The modules have an easy and well-tested way to call arbitrary Git commands; in the future, the interface will also provide specialized methods for doing easily operations which are not totally trivial to do over the generic command interface.</p>
<p>While some commands can be executed outside of any context (e.g. 'version' or 'init'), most operations require a repository context, which in practice means getting an instance of the Git object using the <b>repository()</b> constructor. (In the future, we will also get a <b>new_repository()</b> constructor.) All commands called as methods of the object are then executed in the context of the repository.</p>
<p>Part of the &quot;repository state&quot; is also information about path to the attached working copy (unless you work with a bare repository). You can also navigate inside of the working copy using the wc_chdir() method. (Note that the repository object is self-contained and will not change working directory of your process.)</p>
<p>TODO: In the future, we might also do</p>

<pre>        my $remoterepo = $repo-&gt;remote_repository (Name =&gt; 'cogito', Branch =&gt; 'master');
        $remoterepo ||= Git-&gt;remote_repository ('http://git.or.cz/cogito.git/');
        my @refs = $remoterepo-&gt;refs();
</pre>
<p>Currently, the module merely wraps calls to external Git tools. In the future, it will provide a much faster way to interact with Git by linking directly to libgit. This should be completely opaque to the user, though (performance increase notwithstanding).</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>repository ( OPTIONS )</dt> 
 
<dt>repository ( DIRECTORY )</dt> 
 
<dt>repository ()</dt> 
<dd>Construct a new repository object. &quot;OPTIONS&quot; are passed in a hash like fashion, using key and value pairs. Possible options are: <p><b>Repository</b> - Path to the Git repository.</p> <p><b>WorkingCopy</b> - Path to the associated working copy; not strictly required as many commands will happily crunch on a bare repository.</p> <p><b>WorkingSubdir</b> - Subdirectory in the working copy to work inside. Just left undefined if you do not want to limit the scope of operations.</p> <p><b>Directory</b> - Path to the Git working directory in its usual setup. The &quot;.git&quot; directory is searched in the directory and all the parent directories; if found, &quot;WorkingCopy&quot; is set to the directory containing it and &quot;Repository&quot; to the &quot;.git&quot; directory itself. If no &quot;.git&quot; directory was found, the &quot;Directory&quot; is assumed to be a bare repository, &quot;Repository&quot; is set to point at it and &quot;WorkingCopy&quot; is left undefined. If the $GIT_DIR environment variable is set, things behave as expected as well.</p> <p>You should not use both &quot;Directory&quot; and either of &quot;Repository&quot; and &quot;WorkingCopy&quot; - the results of that are undefined.</p> <p>Alternatively, a directory path may be passed as a single scalar argument to the constructor; it is equivalent to setting only the &quot;Directory&quot; option field.</p> <p>Calling the constructor with no options whatsoever is equivalent to calling it with &quot;Directory =&gt; '.'&quot;. In general, if you are building a standard porcelain command, simply doing &quot;Git-&gt;repository()&quot; should do the right thing and setup the object to reflect exactly where the user is right now.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>command ( COMMAND [, ARGUMENTS... ] )</dt> 
 
<dt>command ( [ COMMAND, ARGUMENTS... ], { Opt =&gt; Val ... } )</dt> 
<dd>Execute the given Git &quot;COMMAND&quot; (specify it without the 'git-' prefix), optionally with the specified extra &quot;ARGUMENTS&quot;. <p>The second more elaborate form can be used if you want to further adjust the command execution. Currently, only one option is supported:</p> <p><b>STDERR</b> - How to deal with the command's error output. By default (&quot;undef&quot;) it is delivered to the caller's &quot;STDERR&quot;. A false value (0 or '') will cause it to be thrown away. If you want to process it, you can get it in a filehandle you specify, but you must be extremely careful; if the error output is not very short and you want to read it in the same process as where you called command(), you are set up for a nice deadlock!</p> <p>The method can be called without any instance or on a specified Git repository (in that case the command will be run in the repository context).</p> <p>In scalar context, it returns all the command output in a single string (verbatim).</p> <p>In array context, it returns an array containing lines printed to the command's stdout (without trailing newlines).</p> <p>In both cases, the command's stdin and stderr are the same as the caller's.</p> </dd> 
<dt>command_oneline ( COMMAND [, ARGUMENTS... ] )</dt> 
 
<dt>command_oneline ( [ COMMAND, ARGUMENTS... ], { Opt =&gt; Val ... } )</dt> 
<dd>Execute the given &quot;COMMAND&quot; in the same way as <b>command()</b> does but always return a scalar string containing the first line of the command's standard output.</dd> 
<dt>command_output_pipe ( COMMAND [, ARGUMENTS... ] )</dt> 
 
<dt>command_output_pipe ( [ COMMAND, ARGUMENTS... ], { Opt =&gt; Val ... } )</dt> 
<dd>Execute the given &quot;COMMAND&quot; in the same way as <b>command()</b> does but return a pipe filehandle from which the command output can be read. <p>The function can return &quot;($pipe, $ctx)&quot; in array context. See command_close_pipe() for details.</p> </dd> 
<dt>command_input_pipe ( COMMAND [, ARGUMENTS... ] )</dt> 
 
<dt>command_input_pipe ( [ COMMAND, ARGUMENTS... ], { Opt =&gt; Val ... } )</dt> 
<dd>Execute the given &quot;COMMAND&quot; in the same way as <b>command_output_pipe()</b> does but return an input pipe filehandle instead; the command output is not captured. <p>The function can return &quot;($pipe, $ctx)&quot; in array context. See command_close_pipe() for details.</p> </dd> 
<dt>command_close_pipe ( PIPE [, CTX ] )</dt> 
<dd>Close the &quot;PIPE&quot; as returned from &quot;command_*_pipe()&quot;, checking whether the command finished successfully. The optional &quot;CTX&quot; argument is required if you want to see the command name in the error message, and it is the second value returned by &quot;command_*_pipe()&quot; when called in array context. The call idiom is:  <pre>        my ($fh, $ctx) = $r-&gt;command_output_pipe('status');
        while (&lt;$fh&gt;) { ... }
        $r-&gt;command_close_pipe($fh, $ctx);
    </pre> <p>Note that you should not rely on whatever actually is in &quot;CTX&quot;; currently it is simply the command name but in future the context might have more complicated structure.</p> </dd> 
<dt>command_bidi_pipe ( COMMAND [, ARGUMENTS... ] )</dt> 
<dd>Execute the given &quot;COMMAND&quot; in the same way as <b>command_output_pipe()</b> does but return both an input pipe filehandle and an output pipe filehandle. <p>The function will return &quot;($pid, $pipe_in, $pipe_out, $ctx)&quot;. See command_close_bidi_pipe() for details.</p> </dd> 
<dt>command_close_bidi_pipe ( PID, PIPE_IN, PIPE_OUT [, CTX] )</dt> 
<dd>Close the &quot;PIPE_IN&quot; and &quot;PIPE_OUT&quot; as returned from command_bidi_pipe(), checking whether the command finished successfully. The optional &quot;CTX&quot; argument is required if you want to see the command name in the error message, and it is the fourth value returned by command_bidi_pipe(). The call idiom is:  <pre>        my ($pid, $in, $out, $ctx) = $r-&gt;command_bidi_pipe(qw(cat-file --batch-check));
        print $out &quot;000000000\n&quot;;
        while (&lt;$in&gt;) { ... }
        $r-&gt;command_close_bidi_pipe($pid, $in, $out, $ctx);
    </pre> <p>Note that you should not rely on whatever actually is in &quot;CTX&quot;; currently it is simply the command name but in future the context might have more complicated structure.</p> <p>&quot;PIPE_IN&quot; and &quot;PIPE_OUT&quot; may be &quot;undef&quot; if they have been closed prior to calling this function. This may be useful in a query-response type of commands where caller first writes a query and later reads response, eg:</p>  <pre>        my ($pid, $in, $out, $ctx) = $r-&gt;command_bidi_pipe(qw(cat-file --batch-check));
        print $out &quot;000000000\n&quot;;
        close $out;
        while (&lt;$in&gt;) { ... }
        $r-&gt;command_close_bidi_pipe($pid, $in, undef, $ctx);
    </pre> <p>This idiom may prevent potential dead locks caused by data sent to the output pipe not being flushed and thus not reaching the executed command.</p> </dd> 
<dt>command_noisy ( COMMAND [, ARGUMENTS... ] )</dt> 
<dd>Execute the given &quot;COMMAND&quot; in the same way as <b>command()</b> does but do not capture the command output - the standard output is not redirected and goes to the standard output of the caller application. <p>While the method is called <b>command_noisy()</b>, you might want to as well use it for the most silent Git commands which you know will never pollute your stdout but you want to avoid the overhead of the pipe setup when calling them.</p> <p>The function returns only after the command has finished running.</p> </dd> 
<dt>version ()</dt> 
<dd>Return the Git version in use.</dd> 
<dt>exec_path ()</dt> 
<dd>Return path to the Git sub-command executables (the same as &quot;git --exec-path&quot;). Useful mostly only internally.</dd> 
<dt>html_path ()</dt> 
<dd>Return path to the Git html documentation (the same as &quot;git --html-path&quot;). Useful mostly only internally.</dd> 
<dt>get_tz_offset ( TIME )</dt> 
<dd>Return the time zone offset from GMT in the form +/-HHMM where HH is the number of hours from GMT and MM is the number of minutes. This is the equivalent of what strftime(&quot;%z&quot;, ...) would provide on a GNU platform. <p>If TIME is not supplied, the current local time is used.</p> </dd> 
<dt>get_record ( FILEHANDLE, INPUT_RECORD_SEPARATOR )</dt> 
<dd>Read one record from FILEHANDLE delimited by INPUT_RECORD_SEPARATOR, removing any trailing INPUT_RECORD_SEPARATOR.</dd> 
<dt>prompt ( PROMPT , ISPASSWORD )</dt> 
<dd>Query user &quot;PROMPT&quot; and return answer from user. <p>Honours GIT_ASKPASS and SSH_ASKPASS environment variables for querying the user. If no *_ASKPASS variable is set or an error occurred, the terminal is tried as a fallback. If &quot;ISPASSWORD&quot; is set and true, the terminal disables echo.</p> </dd> 
<dt>repo_path ()</dt> 
<dd>Return path to the git repository. Must be called on a repository instance.</dd> 
<dt>wc_path ()</dt> 
<dd>Return path to the working copy. Must be called on a repository instance.</dd> 
<dt>wc_subdir ()</dt> 
<dd>Return path to the subdirectory inside of a working copy. Must be called on a repository instance.</dd> 
<dt>wc_chdir ( SUBDIR )</dt> 
<dd>Change the working copy subdirectory to work within. The &quot;SUBDIR&quot; is relative to the working copy root directory (not the current subdirectory). Must be called on a repository instance attached to a working copy and the directory must exist.</dd> 
<dt>config ( VARIABLE )</dt> 
<dd>Retrieve the configuration &quot;VARIABLE&quot; in the same manner as &quot;config&quot; does. In scalar context requires the variable to be set only one time (exception is thrown otherwise), in array context returns allows the variable to be set multiple times and returns all the values.</dd> 
<dt>config_bool ( VARIABLE )</dt> 
<dd>Retrieve the bool configuration &quot;VARIABLE&quot;. The return value is usable as a boolean in perl (and &quot;undef&quot; if it's not defined, of course).</dd> 
<dt>config_path ( VARIABLE )</dt> 
<dd>Retrieve the path configuration &quot;VARIABLE&quot;. The return value is an expanded path or &quot;undef&quot; if it's not defined.</dd> 
<dt>config_int ( VARIABLE )</dt> 
<dd>Retrieve the integer configuration &quot;VARIABLE&quot;. The return value is simple decimal number. An optional value suffix of 'k', 'm', or 'g' in the config file will cause the value to be multiplied by 1024, 1048576 (1024^2), or 1073741824 (1024^3) prior to output. It would return &quot;undef&quot; if configuration variable is not defined.</dd> 
<dt>config_regexp ( RE )</dt> 
<dd>Retrieve the list of configuration key names matching the regular expression &quot;RE&quot;. The return value is a list of strings matching this regex.</dd> 
<dt>get_colorbool ( NAME )</dt> 
<dd>Finds if color should be used for NAMEd operation from the configuration, and returns boolean (true for &quot;use color&quot;, false for &quot;do not use color&quot;).</dd> 
<dt>get_color ( SLOT, COLOR )</dt> 
<dd>Finds color for SLOT from the configuration, while defaulting to COLOR, and returns the ANSI color escape sequence:  <pre>        print $repo-&gt;get_color(&quot;color.interactive.prompt&quot;, &quot;underline blue white&quot;);
        print &quot;some text&quot;;
        print $repo-&gt;get_color(&quot;&quot;, &quot;normal&quot;);
    </pre> </dd> 
<dt>remote_refs ( REPOSITORY [, GROUPS [, REFGLOBS ] ] )</dt> 
<dd>This function returns a hashref of refs stored in a given remote repository. The hash is in the format &quot;refname =\&quot; hash&gt;. For tags, the &quot;refname&quot; entry contains the tag object while a &quot;refname^{}&quot; entry gives the tagged objects. <p>&quot;REPOSITORY&quot; has the same meaning as the appropriate &quot;git-ls-remote&quot; argument; either a URL or a remote name (if called on a repository instance). &quot;GROUPS&quot; is an optional arrayref that can contain 'tags' to return all the tags and/or 'heads' to return all the heads. &quot;REFGLOB&quot; is an optional array of strings containing a shell-like glob to further limit the refs returned in the hash; the meaning is again the same as the appropriate &quot;git-ls-remote&quot; argument.</p> <p>This function may or may not be called on a repository instance. In the former case, remote names as defined in the repository are recognized as repository specifiers.</p> </dd> 
<dt>ident ( TYPE | IDENTSTR )</dt> 
 
<dt>ident_person ( TYPE | IDENTSTR | IDENTARRAY )</dt> 
<dd>This suite of functions retrieves and parses ident information, as stored in the commit and tag objects or produced by &quot;var GIT_type_IDENT&quot; (thus &quot;TYPE&quot; can be either <i>author</i> or <i>committer</i>; case is insignificant). <p>The &quot;ident&quot; method retrieves the ident information from &quot;git var&quot; and either returns it as a scalar string or as an array with the fields parsed. Alternatively, it can take a prepared ident string (e.g. from the commit object) and just parse it.</p> <p>&quot;ident_person&quot; returns the person part of the ident - name and email; it can take the same arguments as &quot;ident&quot; or the array returned by &quot;ident&quot;.</p> <p>The synopsis is like:</p>  <pre>        my ($name, $email, $time_tz) = ident('author');
        &quot;$name &lt;$email&gt;&quot; eq ident_person('author');
        &quot;$name &lt;$email&gt;&quot; eq ident_person($name);
        $time_tz =~ /^\d+ [+-]\d{4}$/;
    </pre> </dd> 
<dt>hash_object ( TYPE, FILENAME )</dt> 
<dd>Compute the SHA1 object id of the given &quot;FILENAME&quot; considering it is of the &quot;TYPE&quot; object type (&quot;blob&quot;, &quot;commit&quot;, &quot;tree&quot;). <p>The method can be called without any instance or on a specified Git repository, it makes zero difference.</p> <p>The function returns the SHA1 hash.</p> </dd> 
<dt>hash_and_insert_object ( FILENAME )</dt> 
<dd>Compute the SHA1 object id of the given &quot;FILENAME&quot; and add the object to the object database. <p>The function returns the SHA1 hash.</p> </dd> 
<dt>cat_blob ( SHA1, FILEHANDLE )</dt> 
<dd>Prints the contents of the blob identified by &quot;SHA1&quot; to &quot;FILEHANDLE&quot; and returns the number of bytes printed.</dd> 
<dt>credential_read( FILEHANDLE )</dt> 
<dd>Reads credential key-value pairs from &quot;FILEHANDLE&quot;. Reading stops at EOF or when an empty line is encountered. Each line must be of the form &quot;key=value&quot; with a non-empty key. Function returns hash with all read values. Any white space (other than new-line character) is preserved.</dd> 
<dt>credential_write( FILEHANDLE, CREDENTIAL_HASHREF )</dt> 
<dd>Writes credential key-value pairs from hash referenced by &quot;CREDENTIAL_HASHREF&quot; to &quot;FILEHANDLE&quot;. Keys and values cannot contain new-lines or NUL bytes characters, and key cannot contain equal signs nor be empty (if they do Error::Simple is thrown). Any white space is preserved. If value for a key is &quot;undef&quot;, it will be skipped. <p>If 'url' key exists it will be written first. (All the other key-value pairs are written in sorted order but you should not depend on that). Once all lines are written, an empty line is printed.</p> </dd> 
<dt>credential( CREDENTIAL_HASHREF [, OPERATION ] )</dt> 
 
<dt>credential( CREDENTIAL_HASHREF, CODE )</dt> 
<dd>Executes &quot;git credential&quot; for a given set of credentials and specified operation. In both forms &quot;CREDENTIAL_HASHREF&quot; needs to be a reference to a hash which stores credentials. Under certain conditions the hash can change. <p>In the first form, &quot;OPERATION&quot; can be 'fill', 'approve' or 'reject', and function will execute corresponding &quot;git credential&quot; sub-command. If it's omitted 'fill' is assumed. In case of 'fill' the values stored in &quot;CREDENTIAL_HASHREF&quot; will be changed to the ones returned by the &quot;git credential fill&quot; command. The usual usage would look something like:</p>  <pre>        my %cred = (
                'protocol' =&gt; 'https',
                'host' =&gt; 'example.com',
                'username' =&gt; 'bob'
        );
        Git::credential \%cred;
        if (try_to_authenticate($cred{'username'}, $cred{'password'})) {
                Git::credential \%cred, 'approve';
                ... do more stuff ...
        } else {
                Git::credential \%cred, 'reject';
        }
    </pre> <p>In the second form, &quot;CODE&quot; needs to be a reference to a subroutine. The function will execute &quot;git credential fill&quot; to fill the provided credential hash, then call &quot;CODE&quot; with &quot;CREDENTIAL_HASHREF&quot; as the sole argument. If &quot;CODE&quot;'s return value is defined, the function will execute &quot;git credential approve&quot; (if return value yields true) or &quot;git credential reject&quot; (if return value is false). If the return value is undef, nothing at all is executed; this is useful, for example, if the credential could neither be verified nor rejected due to an unrelated network error. The return value is the same as what &quot;CODE&quot; returns. With this form, the usage might look as follows:</p>  <pre>        if (Git::credential {
                'protocol' =&gt; 'https',
                'host' =&gt; 'example.com',
                'username' =&gt; 'bob'
        }, sub {
                my $cred = shift;
                return !!try_to_authenticate($cred-&gt;{'username'},
                                             $cred-&gt;{'password'});
        }) {
                ... do more stuff ...
        }
    </pre> </dd> 
<dt>temp_acquire ( NAME )</dt> 
<dd>Attempts to retrieve the temporary file mapped to the string &quot;NAME&quot;. If an associated temp file has not been created this session or was closed, it is created, cached, and set for autoflush and binmode. <p>Internally locks the file mapped to &quot;NAME&quot;. This lock must be released with temp_release() when the temp file is no longer needed. Subsequent attempts to retrieve temporary files mapped to the same &quot;NAME&quot; while still locked will cause an error. This locking mechanism provides a weak guarantee and is not threadsafe. It does provide some error checking to help prevent temp file refs writing over one another.</p> <p>In general, the File::Handle returned should not be closed by consumers as it defeats the purpose of this caching mechanism. If you need to close the temp file handle, then you should use File::Temp or another temp file faculty directly. If a handle is closed and then requested again, then a warning will issue.</p> </dd> 
<dt>temp_is_locked ( NAME )</dt> 
<dd>Returns true if the internal lock created by a previous temp_acquire() call with &quot;NAME&quot; is still in effect. <p>When temp_acquire is called on a &quot;NAME&quot;, it internally locks the temporary file mapped to &quot;NAME&quot;. That lock will not be released until temp_release() is called with either the original &quot;NAME&quot; or the File::Handle that was returned from the original call to temp_acquire.</p> <p>Subsequent attempts to call temp_acquire() with the same &quot;NAME&quot; will fail unless there has been an intervening temp_release() call for that &quot;NAME&quot; (or its corresponding File::Handle that was returned by the original temp_acquire() call).</p> <p>If true is returned by temp_is_locked() for a &quot;NAME&quot;, an attempt to temp_acquire() the same &quot;NAME&quot; will cause an error unless &quot;temp_release&quot; is first called on that &quot;NAME&quot; (or its corresponding File::Handle that was returned by the original temp_acquire() call).</p> </dd> 
<dt>temp_release ( NAME )</dt> 
 
<dt>temp_release ( FILEHANDLE )</dt> 
<dd>Releases a lock acquired through temp_acquire(). Can be called either with the &quot;NAME&quot; mapping used when acquiring the temp file or with the &quot;FILEHANDLE&quot; referencing a locked temp file. <p>Warns if an attempt is made to release a file that is not locked.</p> <p>The temp file will be truncated before being released. This can help to reduce disk I/O where the system is smart enough to detect the truncation while data is in the output buffers. Beware that after the temp file is released and truncated, any operations on that file may fail miserably until it is re-acquired. All contents are lost between each release and acquire mapped to the same string.</p> </dd> 
<dt>temp_reset ( FILEHANDLE )</dt> 
<dd>Truncates and resets the position of the &quot;FILEHANDLE&quot;.</dd> 
<dt>temp_path ( NAME )</dt> 
 
<dt>temp_path ( FILEHANDLE )</dt> 
<dd>Returns the filename associated with the given tempfile.</dd> 
<dt>prefix_lines ( PREFIX, STRING [, STRING... ])</dt> 
<dd>Prefixes lines in &quot;STRING&quot; with &quot;PREFIX&quot;.</dd> 
<dt>unquote_path ( PATH )</dt> 
<dd>Unquote a quoted path containing c-escapes as returned by ls-files etc. when not using -z or when parsing the output of diff -u.</dd> 
<dt>get_comment_line_char ( )</dt> 
<dd>Gets the core.commentchar configuration value. The value falls-back to '#' if core.commentchar is set to 'auto'.</dd> 
<dt>comment_lines ( STRING [, STRING... ])</dt> 
<dd>Comments lines following core.commentchar configuration.</dd>
</dl> <h2>ERROR HANDLING</h2>
<p>All functions are supposed to throw Perl exceptions in case of errors. See the Error module on how to catch those. Most exceptions are mere Error::Simple instances.</p>
<p>However, the command(), command_oneline() and command_noisy() functions suite can throw &quot;Git::Error::Command&quot; exceptions as well: those are thrown when the external command returns an error code and contain the error code as well as access to the captured command's output. The exception class provides the usual &quot;stringify&quot; and &quot;value&quot; (command's exit code) methods and in addition also a &quot;cmd_output&quot; method that returns either an array or a string with the captured command output (depending on the original function call context; command_noisy() returns &quot;undef&quot;) and $&lt;cmdline&gt; which returns the command and its arguments (but without proper quoting).</p>
<p>Note that the &quot;command_*_pipe()&quot; functions cannot throw this exception since it has no idea whether the command failed or not. You will only find out at the time you &quot;close&quot; the pipe; if you want to have that automated, use command_close_pipe(), which can throw the exception.</p>
<dl> 
<dt>git_cmd_try { CODE } ERRMSG</dt> 
<dd>This magical statement will automatically catch any &quot;Git::Error::Command&quot; exceptions thrown by &quot;CODE&quot; and make your program die with &quot;ERRMSG&quot; on its lips; the message will have %s substituted for the command line and %d for the exit status. This statement is useful mostly for producing more user-friendly error messages. <p>In case of no exception caught the statement returns &quot;CODE&quot;'s return value.</p> <p>Note that this is the only auto-exported function.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2006 by Petr Baudis &lt;pasky@suse.cz&gt;.</p>
<p>This module is free software; it may be used, copied, modified and distributed under the terms of the GNU General Public Licence, either version 2, or (at your option) any later version.</p>
