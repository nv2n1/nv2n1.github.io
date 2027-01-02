---
title: "NetSDS::Util::File(3)"
name: "netsds-util-file"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-file/"
description: "NetSDS::Util::File – file related utilities"
---

<p>NetSDS::Util::File – file related utilities</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::File qw(file_read);
        my $passwd = file_read('/etc/passwd');
        file_move('/etc/passwd', '/tmp/find_this');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Util::File&quot; module contains some routines for files and directories processing tasks like creating, reading, writing, copying and moving files and catalogs.</p>
<p>This module of cource uses such well known things like File::Spec, File::Path, File::Copy and others.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>is_handle($var)</b> - check if argument is a file handle</dt> 
<dd>Parameters: some variable <p>Returns: 1 if it's file handle or undef otherwise</p>  <pre>        if (is_handle($var)) {
                reset_handle($fh);
        }
    </pre> </dd> 
<dt><b>reset_handle($fh)</b> - reset file handle</dt> 
<dd>Parameters: file handle <p>Returns: nothing</p> <p>This function tries to set filehandle to begin of file and set binmode on it.</p>  <pre>        my $fh = file_open('/etc/passwd');
        ...
        do something with file
        ...
        reset_handle($fh); # We can read it from the beginning
    </pre> </dd> 
<dt><b>file_open($file)</b> - open file</dt> 
<dd>Parameters: file name or file handle <p>Returns: file handle</p> <p>This function provides unified API for opening files.</p>  <pre>        my $f = file_open('/etc/passwd');
    </pre> </dd> 
<dt><b>file_read($file)</b> - read file to scalar</dt> 
<dd>Parameters: file name or file handle <p>Returns: scalar content of file</p> <p>This function provides ability to read file content to scalar variable.</p>  <pre>        my $data = file_read('/etc/passwd');
        print &quot;Passwords file: $data\n&quot;;
    </pre> </dd> 
<dt><b>file_write($file, </b><b>$data</b><b>)</b> - write scalar data to file</dt> 
<dd>Parameters: file name or open file handle <p>Returns: length of written data or undef in case of error</p>  <pre>        my $data = 'This should be file';
        file_write('/tmp/file.dat', $data);
    </pre> </dd> 
<dt><b>file_copy($in_file, </b><b>$out_file</b><b>)</b> - copy file</dt> 
<dd>Parameters: input file name, output file name <p>Returns:</p> <p>This function copy file to new location.</p> </dd> 
<dt><b>file_move($in_file, </b><b>$out_file</b><b>)</b> - move file</dt> 
<dd>Parameters: input file name, output file name <p>Returns: 1 or undef</p> <p>This function moves old file to new location.</p> </dd> 
<dt><b>file_temp($dir)</b> - create temporary file</dt> 
<dd>Creates new temp file and return its handle</dd> 
<dt><b>dir_create($dir)</b> - create directory with parents</dt> 
<dd>Parameters: directory name <p>Returns: directory name or undef</p>  <pre>        # Will create all parent catalogs if necessary
        dir_create('/var/log/NetSDS/xxx');
    </pre> </dd> 
<dt><b>dir_delete($dir)</b> - remove directory recursive</dt> 
<dd>Parameters: directory name <p>Returns: dir name or undef if error</p>  <pre>        print &quot;We need no libs!&quot;;
        dir_delete('/usr/lib');
    </pre> </dd> 
<dt><b>dir_read($dir, </b><b>$ext</b><b>)</b> - read files list from catalog</dt> 
<dd>Parameters: directory name, extension of files to read <p>Returns: list of files in catalog</p>  <pre>        my @logs = @{ dir_read('/var/log/httpd', 'log') };
        print &quot;Logs are: &quot; . join (', ', @logs);
    </pre> </dd> 
<dt><b>dir_read_recursive($dir, </b><b>$ext</b><b>, [$res])</b> - read all files list recursive</dt> 
<dd>Parameters: $start catalog, $extension <p>Returns: list of files with extension from parameters</p>  <pre>        my $tpls = dir_read_recursive('/etc/NetSDS', 'tmpl');
        foreach my $tpl (@$tpls) {
                pritn &quot;Template: $tpl\n&quot;;
        }
    </pre> </dd> 
<dt><b>exec_external($prog, [$param1, ... </b><b>$paramN</b><b>])</b> - execute external program</dt> 
<dd>Parameters: pragram name, arguments list (see perldoc -f system) <p>Returns: 1 if ok, undef otherwise</p> <p>This function calls <b>system()</b> with given parameters and returns 1 if everything happened correctly (program executed and returned correct result).</p>  <pre>        if (exec_external('/bin/rm', '-rf', '/')) {
                print &quot;Hey! We removed the world!&quot;;
        }
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None yet</p> <h2>BUGS</h2>
<p>Unknown yet</p> <h2>SEE ALSO</h2>
<p>IO::Handle, IO::Scalar, IO::File, File::Spec, File::Copy, File::Path, <b>system()</b></p> <h2>TODO</h2>
<p>1. Implement more detailed error handling</p> <h2>AUTHOR</h2>
<p>Valentyn Solomko &lt;pere@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
