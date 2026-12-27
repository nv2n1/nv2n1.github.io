---
title: "Tie::File(3)"
name: "tie-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-file/"
description: "Tie::File – Access the lines of a disk file via a Perl array"
---

<p>Tie::File – Access the lines of a disk file via a Perl array</p> <h2>SYNOPSIS</h2>
<pre><code> use Tie::File;
 tie @array, 'Tie::File', filename or die ...;
 $array[0] = 'blah';      # first line of the file is now 'blah'
                            # (line numbering starts at 0)
 print $array[42];        # display line 43 of the file
 $n_recs = @array;        # how many records are in the file?
 $#array -= 2;            # chop two records off the end
 for (@array) {
   s/PERL/Perl/g;        # Replace PERL with Perl everywhere in the file
 }
 # These are just like regular push, pop, unshift, shift, and splice
 # Except that they modify the file in the way you would expect
 push @array, new recs...;
 my $r1 = pop @array;
 unshift @array, new recs...;
 my $r2 = shift @array;
 @old_recs = splice @array, 3, 7, new recs...;
 untie @array;            # all finished</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Tie::File&quot; represents a regular text file as a Perl array. Each element in the array corresponds to a record in the file. The first line of the file is element 0 of the array; the second line is element 1, and so on.</p>
<p>The file is <i>not</i> loaded into memory, so this will work even for gigantic files.</p>
<p>Changes to the array are reflected in the file immediately.</p>
<p>Lazy people and beginners may now stop reading the manual.</p> <h3>&quot;unicode&quot;</h3>
<p>You can read a unicode (UTF-8) file by providing a file handle opened with the desired encoding. It is not safe to write to one because the length in bytes and in characters is often different, Tie::File will miscalculate the length of writes, overwriting parts of other records.</p> <h3>&quot;recsep&quot;</h3>
<p>What is a 'record'? By default, the meaning is the same as for the &quot;&lt;...&gt;&quot; operator: It's a string terminated by $/, which is probably &quot;\n&quot;. (Minor exception: on DOS and Win32 systems, a 'record' is a string terminated by &quot;\r\n&quot;.) You may change the definition of &quot;record&quot; by supplying the &quot;recsep&quot; option in the &quot;tie&quot; call:</p>

<pre>        tie @array, 'Tie::File', $file, recsep =&gt; 'es';
</pre>
<p>This says that records are delimited by the string &quot;es&quot;. If the file contained the following data:</p>

<pre>        Curse these pesky flies!\n
</pre>
<p>then the @array would appear to have four elements:</p>

<pre>        &quot;Curse th&quot;
        &quot;e p&quot;
        &quot;ky fli&quot;
        &quot;!\n&quot;
</pre>
<p>An undefined value is not permitted as a record separator. Perl's special &quot;paragraph mode&quot; semantics (à la &quot;$/ = &quot;&quot;&quot;) are not emulated.</p>
<p>Records read from the tied array do not have the record separator string on the end; this is to allow</p>

<pre>        $array[17] .= &quot;extra&quot;;
</pre>
<p>to work as expected.</p>
<p>(See &quot;autochomp&quot;, below.) Records stored into the array will have the record separator string appended before they are written to the file, if they don't have one already. For example, if the record separator string is &quot;\n&quot;, then the following two lines do exactly the same thing:</p>

<pre>        $array[17] = &quot;Cherry pie&quot;;
        $array[17] = &quot;Cherry pie\n&quot;;
</pre>
<p>The result is that the contents of line 17 of the file will be replaced with &quot;Cherry pie&quot;; a newline character will separate line 17 from line 18. This means that this code will do nothing:</p>

<pre>        chomp $array[17];
</pre>
<p>Because the &quot;chomp&quot;ed value will have the separator reattached when it is written back to the file. There is no way to create a file whose trailing record separator string is missing.</p>
<p>Inserting records that <i>contain</i> the record separator string is not supported by this module. It will probably produce a reasonable result, but what this result will be may change in a future version. Use 'splice' to insert records or to replace one record with several.</p> <h3>&quot;autochomp&quot;</h3>
<p>Normally, array elements have the record separator removed, so that if the file contains the text</p>

<pre>        Gold
        Frankincense
        Myrrh
</pre>
<p>the tied array will appear to contain &quot;(&quot;Gold&quot;, &quot;Frankincense&quot;, &quot;Myrrh&quot;)&quot;. If you set &quot;autochomp&quot; to a false value, the record separator will not be removed. If the file above was tied with</p>

<pre>        tie @gifts, &quot;Tie::File&quot;, $gifts, autochomp =&gt; 0;
</pre>
<p>then the array @gifts would appear to contain &quot;(&quot;Gold\n&quot;, &quot;Frankincense\n&quot;, &quot;Myrrh\n&quot;)&quot;, or (on Win32 systems) &quot;(&quot;Gold\r\n&quot;, &quot;Frankincense\r\n&quot;, &quot;Myrrh\r\n&quot;)&quot;.</p> <h3>&quot;mode&quot;</h3>
<p>Normally, the specified file will be opened for read and write access, and will be created if it does not exist. (That is, the flags &quot;O_RDWR | O_CREAT&quot; are supplied in the &quot;open&quot; call.) If you want to change this, you may supply alternative flags in the &quot;mode&quot; option. See Fcntl for a listing of available flags. For example:</p>

<pre>        # open the file if it exists, but fail if it does not exist
        use Fcntl 'O_RDWR';
        tie @array, 'Tie::File', $file, mode =&gt; O_RDWR;
        # create the file if it does not exist
        use Fcntl 'O_RDWR', 'O_CREAT';
        tie @array, 'Tie::File', $file, mode =&gt; O_RDWR | O_CREAT;
        # open an existing file in read-only mode
        use Fcntl 'O_RDONLY';
        tie @array, 'Tie::File', $file, mode =&gt; O_RDONLY;
</pre>
<p>Opening the data file in write-only or append mode is not supported.</p> <h3>&quot;memory&quot;</h3>
<p>This is an upper limit on the amount of memory that &quot;Tie::File&quot; will consume at any time while managing the file. This is used for two things: managing the <i>read cache</i> and managing the <i>deferred write</i> <i>buffer</i>.</p>
<p>Records read in from the file are cached, to avoid having to re-read them repeatedly. If you read the same record twice, the first time it will be stored in memory, and the second time it will be fetched from the <i>read cache</i>. The amount of data in the read cache will not exceed the value you specified for &quot;memory&quot;. If &quot;Tie::File&quot; wants to cache a new record, but the read cache is full, it will make room by expiring the least-recently visited records from the read cache.</p>
<p>The default memory limit is 2Mib. You can adjust the maximum read cache size by supplying the &quot;memory&quot; option. The argument is the desired cache size, in bytes.</p>

<pre> # I have a lot of memory, so use a large cache to speed up access
 tie @array, 'Tie::File', $file, memory =&gt; 20_000_000;
</pre>
<p>Setting the memory limit to 0 will inhibit caching; records will be fetched from disk every time you examine them.</p>
<p>The &quot;memory&quot; value is not an absolute or exact limit on the memory used. &quot;Tie::File&quot; objects contains some structures besides the read cache and the deferred write buffer, whose sizes are not charged against &quot;memory&quot;.</p>
<p>The cache itself consumes about 310 bytes per cached record, so if your file has many short records, you may want to decrease the cache memory limit, or else the cache overhead may exceed the size of the cached data.</p> <h3>&quot;dw_size&quot;</h3>
<p>(This is an advanced feature. Skip this section on first reading.)</p>
<p>If you use deferred writing (See &quot;Deferred Writing&quot;, below) then data you write into the array will not be written directly to the file; instead, it will be saved in the <i>deferred write buffer</i> to be written out later. Data in the deferred write buffer is also charged against the memory limit you set with the &quot;memory&quot; option.</p>
<p>You may set the &quot;dw_size&quot; option to limit the amount of data that can be saved in the deferred write buffer. This limit may not exceed the total memory limit. For example, if you set &quot;dw_size&quot; to 1000 and &quot;memory&quot; to 2500, that means that no more than 1000 bytes of deferred writes will be saved up. The space available for the read cache will vary, but it will always be at least 1500 bytes (if the deferred write buffer is full) and it could grow as large as 2500 bytes (if the deferred write buffer is empty.)</p>
<p>If you don't specify a &quot;dw_size&quot;, it defaults to the entire memory limit.</p> <h3>Option Format</h3>
<p>&quot;-mode&quot; is a synonym for &quot;mode&quot;. &quot;-recsep&quot; is a synonym for &quot;recsep&quot;. &quot;-memory&quot; is a synonym for &quot;memory&quot;. You get the idea.</p> <h2>Public Methods</h2>
<p>The &quot;tie&quot; call returns an object, say $o. You may call</p>

<pre>        $rec = $o-&gt;FETCH($n);
        $o-&gt;STORE($n, $rec);
</pre>
<p>to fetch or store the record at line $n, respectively; similarly the other tied array methods. (See perltie for details.) You may also call the following methods on this object:</p> <h3>&quot;flock&quot;</h3>
<pre>        $o-&gt;flock(MODE)
</pre>
<p>will lock the tied file. &quot;MODE&quot; has the same meaning as the second argument to the Perl built-in &quot;flock&quot; function; for example &quot;LOCK_SH&quot; or &quot;LOCK_EX | LOCK_NB&quot;. (These constants are provided by the &quot;use Fcntl ':flock'&quot; declaration.)</p>
<p>&quot;MODE&quot; is optional; the default is &quot;LOCK_EX&quot;.</p>
<p>&quot;Tie::File&quot; maintains an internal table of the byte offset of each record it has seen in the file.</p>
<p>When you use &quot;flock&quot; to lock the file, &quot;Tie::File&quot; assumes that the read cache is no longer trustworthy, because another process might have modified the file since the last time it was read. Therefore, a successful call to &quot;flock&quot; discards the contents of the read cache and the internal record offset table.</p>
<p>&quot;Tie::File&quot; promises that the following sequence of operations will be safe:</p>

<pre>        my $o = tie @array, &quot;Tie::File&quot;, $filename;
        $o-&gt;flock;
</pre>
<p>In particular, &quot;Tie::File&quot; will <i>not</i> read or write the file during the &quot;tie&quot; call. (Exception: Using &quot;mode =&gt; O_TRUNC&quot; will, of course, erase the file during the &quot;tie&quot; call. If you want to do this safely, then open the file without &quot;O_TRUNC&quot;, lock the file, and use &quot;@array = ()&quot;.)</p>
<p>The best way to unlock a file is to discard the object and untie the array. It is probably unsafe to unlock the file without also untying it, because if you do, changes may remain unwritten inside the object. That is why there is no shortcut for unlocking. If you really want to unlock the file prematurely, you know what to do; if you don't know what to do, then don't do it.</p>
<p>All the usual warnings about file locking apply here. In particular, note that file locking in Perl is <b>advisory</b>, which means that holding a lock will not prevent anyone else from reading, writing, or erasing the file; it only prevents them from getting another lock at the same time. Locks are analogous to green traffic lights: If you have a green light, that does not prevent the idiot coming the other way from plowing into you sideways; it merely guarantees to you that the idiot does not also have a green light at the same time.</p> <h3>&quot;autochomp&quot;</h3>
<pre>        my $old_value = $o-&gt;autochomp(0);    # disable autochomp option
        my $old_value = $o-&gt;autochomp(1);    #  enable autochomp option
        my $ac = $o-&gt;autochomp();   # recover current value
</pre>
<p>See &quot;autochomp&quot;, above.</p> <h3>&quot;defer&quot;, &quot;flush&quot;, &quot;discard&quot;, and &quot;autodefer&quot;</h3>
<p>See &quot;Deferred Writing&quot;, below.</p> <h3>&quot;offset&quot;</h3>
<pre>        $off = $o-&gt;offset($n);
</pre>
<p>This method returns the byte offset of the start of the $nth record in the file. If there is no such record, it returns an undefined value.</p> <h2>Tying to an already-opened filehandle</h2>
<p>If $fh is a filehandle, such as is returned by &quot;IO::File&quot; or one of the other &quot;IO&quot; modules, you may use:</p>

<pre>        tie @array, 'Tie::File', $fh, ...;
</pre>
<p>Similarly if you opened that handle &quot;FH&quot; with regular &quot;open&quot; or &quot;sysopen&quot;, you may use:</p>

<pre>        tie @array, 'Tie::File', \*FH, ...;
</pre>
<p>Handles that were opened write-only won't work. Handles that were opened read-only will work as long as you don't try to modify the array. Handles must be attached to seekable sources of data---that means no pipes or sockets. If &quot;Tie::File&quot; can detect that you supplied a non-seekable handle, the &quot;tie&quot; call will throw an exception. (On Unix systems, it can detect this.)</p>
<p>Note that Tie::File will only close any filehandles that it opened internally. If you passed it a filehandle as above, you &quot;own&quot; the filehandle, and are responsible for closing it after you have untied the @array.</p>
<p>Tie::File calls &quot;binmode&quot; on filehandles that it opens internally, but not on filehandles passed in by the user. For consistency, especially if using the tied files cross-platform, you may wish to call &quot;binmode&quot; on the filehandle prior to tying the file.</p> <h2>Deferred Writing</h2>
<p>(This is an advanced feature. Skip this section on first reading.)</p>
<p>Normally, modifying a &quot;Tie::File&quot; array writes to the underlying file immediately. Every assignment like &quot;$a[3] = ...&quot; rewrites as much of the file as is necessary; typically, everything from line 3 through the end will need to be rewritten. This is the simplest and most transparent behavior. Performance even for large files is reasonably good.</p>
<p>However, under some circumstances, this behavior may be excessively slow. For example, suppose you have a million-record file, and you want to do:</p>

<pre>        for (@FILE) {
          $_ = &quot;&gt; $_&quot;;
        }
</pre>
<p>The first time through the loop, you will rewrite the entire file, from line 0 through the end. The second time through the loop, you will rewrite the entire file from line 1 through the end. The third time through the loop, you will rewrite the entire file from line 2 to the end. And so on.</p>
<p>If the performance in such cases is unacceptable, you may defer the actual writing, and then have it done all at once. The following loop will perform much better for large files:</p>

<pre>        (tied @a)-&gt;defer;
        for (@a) {
          $_ = &quot;&gt; $_&quot;;
        }
        (tied @a)-&gt;flush;
</pre>
<p>If &quot;Tie::File&quot;'s memory limit is large enough, all the writing will done in memory. Then, when you call &quot;-&gt;flush&quot;, the entire file will be rewritten in a single pass.</p>
<p>(Actually, the preceding discussion is something of a fib. You don't need to enable deferred writing to get good performance for this common case, because &quot;Tie::File&quot; will do it for you automatically unless you specifically tell it not to. See &quot;Autodeferring&quot;, below.)</p>
<p>Calling &quot;-&gt;flush&quot; returns the array to immediate-write mode. If you wish to discard the deferred writes, you may call &quot;-&gt;discard&quot; instead of &quot;-&gt;flush&quot;. Note that in some cases, some of the data will have been written already, and it will be too late for &quot;-&gt;discard&quot; to discard all the changes. Support for &quot;-&gt;discard&quot; may be withdrawn in a future version of &quot;Tie::File&quot;.</p>
<p>Deferred writes are cached in memory up to the limit specified by the &quot;dw_size&quot; option (see above). If the deferred-write buffer is full and you try to write still more deferred data, the buffer will be flushed. All buffered data will be written immediately, the buffer will be emptied, and the now-empty space will be used for future deferred writes.</p>
<p>If the deferred-write buffer isn't yet full, but the total size of the buffer and the read cache would exceed the &quot;memory&quot; limit, the oldest records will be expired from the read cache until the total size is under the limit.</p>
<p>&quot;push&quot;, &quot;pop&quot;, &quot;shift&quot;, &quot;unshift&quot;, and &quot;splice&quot; cannot be deferred. When you perform one of these operations, any deferred data is written to the file and the operation is performed immediately. This may change in a future version.</p>
<p>If you resize the array with deferred writing enabled, the file will be resized immediately, but deferred records will not be written. This has a surprising consequence: &quot;@a = (...)&quot; erases the file immediately, but the writing of the actual data is deferred. This might be a bug. If it is a bug, it will be fixed in a future version.</p> <h3>Autodeferring</h3>
<p>&quot;Tie::File&quot; tries to guess when deferred writing might be helpful, and to turn it on and off automatically.</p>

<pre>        for (@a) {
          $_ = &quot;&gt; $_&quot;;
        }
</pre>
<p>In this example, only the first two assignments will be done immediately; after this, all the changes to the file will be deferred up to the user-specified memory limit.</p>
<p>You should usually be able to ignore this and just use the module without thinking about deferring. However, special applications may require fine control over which writes are deferred, or may require that all writes be immediate. To disable the autodeferment feature, use</p>

<pre>        (tied @o)-&gt;autodefer(0);
</pre>
<p>or</p>

<pre>        tie @array, 'Tie::File', $file, autodefer =&gt; 0;
</pre>
<p>Similarly, &quot;-&gt;autodefer(1)&quot; re-enables autodeferment, and &quot;-&gt;autodefer()&quot; recovers the current value of the autodefer setting.</p> <h2>CONCURRENT ACCESS TO FILES</h2>
<p>Caching and deferred writing are inappropriate if you want the same file to be accessed simultaneously from more than one process. Other optimizations performed internally by this module are also incompatible with concurrent access. A future version of this module will support a &quot;concurrent =&gt; 1&quot; option that enables safe concurrent access.</p>
<p>Previous versions of this documentation suggested using &quot;memory =&gt; 0&quot; for safe concurrent access. This was mistaken. Tie::File will not support safe concurrent access before version 0.96.</p> <h2>CAVEATS</h2>
<p>(That's Latin for 'warnings'.)</p>
<ul> <li>Reasonable effort was made to make this module efficient. Nevertheless, changing the size of a record in the middle of a large file will always be fairly slow, because everything after the new record must be moved.</li> <li>The behavior of tied arrays is not precisely the same as for regular arrays. For example:  <pre>        # This DOES print &quot;How unusual!&quot;
        undef $a[10];  print &quot;How unusual!\n&quot; if defined $a[10];
    </pre> <p>&quot;undef&quot;-ing a &quot;Tie::File&quot; array element just blanks out the corresponding record in the file. When you read it back again, you'll get the empty string, so the supposedly-&quot;undef&quot;'ed value will be defined. Similarly, if you have &quot;autochomp&quot; disabled, then</p>  <pre>        # This DOES print &quot;How unusual!&quot; if 'autochomp' is disabled
        undef $a[10];
        print &quot;How unusual!\n&quot; if $a[10];
    </pre> <p>Because when &quot;autochomp&quot; is disabled, $a[10] will read back as &quot;\n&quot; (or whatever the record separator string is.)</p> <p>There are other minor differences, particularly regarding &quot;exists&quot; and &quot;delete&quot;, but in general, the correspondence is extremely close.</p> </li> <li>I have supposed that since this module is concerned with file I/O, almost all normal use of it will be heavily I/O bound. This means that the time to maintain complicated data structures inside the module will be dominated by the time to actually perform the I/O. When there was an opportunity to spend CPU time to avoid doing I/O, I usually tried to take it.</li> <li>You might be tempted to think that deferred writing is like transactions, with &quot;flush&quot; as &quot;commit&quot; and &quot;discard&quot; as &quot;rollback&quot;, but it isn't, so don't.</li> <li>There is a large memory overhead for each record offset and for each cache entry: about 310 bytes per cached data record, and about 21 bytes per offset table entry. <p>The per-record overhead will limit the maximum number of records you can access per file. Note that <i>accessing</i> the length of the array via &quot;$x = scalar @tied_file&quot; accesses <b>all</b> records and stores their offsets. The same for &quot;foreach (@tied_file)&quot;, even if you exit the loop early.</p> </li>
</ul> <h2>SUBCLASSING</h2>
<p>This version promises absolutely nothing about the internals, which may change without notice. A future version of the module will have a well-defined and stable subclassing API.</p> <h2>WHAT ABOUT &quot;DB_File&quot;?</h2>
<p>People sometimes point out that DB_File will do something similar, and ask why &quot;Tie::File&quot; module is necessary.</p>
<p>There are a number of reasons that you might prefer &quot;Tie::File&quot;. A list is available at &quot;&lt;http://perl.plover.com/TieFile/why-not-DB_File&gt;&quot;.</p> <h2>AUTHOR</h2>
<p>Mark Jason Dominus</p>
<p>To contact the author, send email to: &quot;mjd-perl-tiefile+@plover.com&quot;</p>
<p>To receive an announcement whenever a new version of this module is released, send a blank email message to &quot;mjd-perl-tiefile-subscribe@plover.com&quot;.</p>
<p>The most recent version of this module, including documentation and any news of importance, will be available at</p>

<pre>        http://perl.plover.com/TieFile/
</pre> <h2>LICENSE</h2>
<p>&quot;Tie::File&quot; version 0.96 is copyright (C) 2003 Mark Jason Dominus.</p>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>These terms are your choice of any of (1) the Perl Artistic Licence, or (2) version 2 of the GNU General Public License as published by the Free Software Foundation, or (3) any later version of the GNU General Public License.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this library program; it should be in the file &quot;COPYING&quot;. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
<p>For licensing inquiries, contact the author at:</p>

<pre>        Mark Jason Dominus
        255 S. Warnock St.
        Philadelphia, PA 19107
</pre> <h2>WARRANTY</h2>
<p>&quot;Tie::File&quot; version 0.98 comes with ABSOLUTELY NO WARRANTY. For details, see the license.</p> <h2>THANKS</h2>
<p>Gigantic thanks to Jarkko Hietaniemi, for agreeing to put this in the core when I hadn't written it yet, and for generally being helpful, supportive, and competent. (Usually the rule is &quot;choose any one.&quot;) Also big thanks to Abhijit Menon-Sen for all of the same things.</p>
<p>Special thanks to Craig Berry and Peter Prymmer (for VMS portability help), Randy Kobes (for Win32 portability help), Clinton Pierce and Autrijus Tang (for heroic eleventh-hour Win32 testing above and beyond the call of duty), Michael G Schwern (for testing advice), and the rest of the CPAN testers (for testing generally).</p>
<p>Special thanks to Tels for suggesting several speed and memory optimizations.</p>
<p>Additional thanks to: Edward Avis / Mattia Barbon / Tom Christiansen / Gerrit Haase / Gurusamy Sarathy / Jarkko Hietaniemi (again) / Nikola Knezevic / John Kominetz / Nick Ing-Simmons / Tassilo von Parseval / H. Dieter Pearcey / Slaven Rezic / Eric Roode / Peter Scott / Peter Somu / Autrijus Tang (again) / Tels (again) / Juerd Waalboer / Todd Rinaldo</p> <h2>TODO</h2>
<p>More tests. (Stuff I didn't think of yet.)</p>
<p>Paragraph mode?</p>
<p>Fixed-length mode. Leave-blanks mode.</p>
<p>Maybe an autolocking mode?</p>
<p>For many common uses of the module, the read cache is a liability. For example, a program that inserts a single record, or that scans the file once, will have a cache hit rate of zero. This suggests a major optimization: The cache should be initially disabled. Here's a hybrid approach: Initially, the cache is disabled, but the cache code maintains statistics about how high the hit rate would be *if* it were enabled. When it sees the hit rate get high enough, it enables itself. The STAT comments in this code are the beginning of an implementation of this.</p>
<p>Record locking with <b>fcntl()</b>? Then the module might support an undo log and get real transactions. What a tour de force that would be.</p>
<p>Keeping track of the highest cached record. This would allow reads-in-a-row to skip the cache lookup faster (if reading from 1..N with empty cache at start, the last cached value will be always N-1).</p>
<p>More tests.</p>
