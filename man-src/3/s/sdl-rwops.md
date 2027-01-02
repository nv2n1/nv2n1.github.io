---
title: "SDL::RWOps(3)"
name: "sdl-rwops"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-rwops/"
description: "SDL::RWOps – SDL Bindings to SDL_RWops"
---

<p>SDL::RWOps -- SDL Bindings to SDL_RWops</p> <h2>CATEGORY</h2>
<p>TODO, Core, Structure</p> <h2>SYNOPSIS</h2>
<pre><code>  # The following example will load several png's from a single file to an array of SDL::Surface's.
  # Useful for e.g. levelfiles.
  use SDL;
  use SDL::Image;
  use SDL::RWOps;
  use SDL::Surface;
  
  # the file contains a 32-byte header with lengths of data blocks, followed by the data blocks itself
  my $file   = '/path/to/file/containing_image_data.dat';
  my $header = ''; # up to eight 32-bit integers specifying the length of the data blocks (images)
  my @images = ''; # we push the surfaces to that array later
  
  open(FH, "&lt;$file") or die "Can't open file $file";
  binmode(FH);
  read(FH, $header, 32); # read 32 bytes of data
  my @blocks = unpack( 'V*', $header ); # unpack the block sizes
  foreach my $block_size (@blocks) {
      if($block_size) {
          my $image = '';
          read(FH, $image, $block_size);
          my $rw = SDL::RWOps-&gt;new_const_mem( $image );
          push(@images, SDL::Image::load_PNG_rw( $rw );
      }
  }
  close(FH);
  
  # ... now do something with the surfaces</code></pre><p>SDL::RWOps is an "undocumented" feature of SDL, allowing you to use pointers to memory instead of files (though it can handle files too) for things such as images or samples. The primary advantage of this feature is that many libraries load files from the filesystem themselves, leaving you a bit stuck if you want to implement your own special file access, such as an archive format. Fortunately many libraries, such as SDL_image, provide additional methods designed to read from an SDL_RWops, so that you can provide the data in whatever way you like.</p><p>An example usage would be to put a bunch of resources in a zip file and use Zziplib to access them easily.</p><h2>METHODS</h2> <h3>rw_from_file(file,mode)</h3>
<p>rw_from_file creates a new SDL::RWOps structure for reading from and/or writing to a named file. The mode string is treated the same as in a call to the C library's <b>fopen()</b>. <b>SDL::rw_from_file()</b> returns a SDL::RWOps structure on success or undef on failure.</p>

<pre>        Mode Strings:
        
        &quot;r&quot;     Open a file for reading. The file must exist.
        &quot;w&quot;     Create an empty file for writing. If a file with the same name already exists its content is erased and the file is treated as a new empty file.
        
        &quot;a&quot;     Append to a file. Writing operations append data at the end of the file. The file is created if it does not exist.
        &quot;r+&quot;    Open a file for update both reading and writing. The file must exist.
        &quot;w+&quot;    Create an empty file for both reading and writing. 
                If a file with the same name already exists its content is erased and the file is treated as a new empty file.
        &quot;a+&quot;    Open a file for reading and appending. All writing operations are performed at the end of the file, protecting the previous content to be overwritten.
                You can reposition (fseek, rewind) the internal pointer to anywhere in the file for reading, but writing operations will move it back to the end of file.                The file is created if it does not exist.
</pre>
<p>NOTE: In order to open a file as a binary file, a &quot;b&quot; character has to be included in the mode string. This additional &quot;b&quot; character can either be appended at the end of the string (thus making the following compound modes: &quot;rb&quot;, &quot;wb&quot;, &quot;ab&quot;, &quot;r+b&quot;, &quot;w+b&quot;, &quot;a+b&quot;) or be inserted between the letter and the &quot;+&quot; sign for the mixed modes (&quot;rb+&quot;, &quot;wb+&quot;, &quot;ab+&quot;). Additional characters may follow the sequence, although they should have no effect. For example, &quot;t&quot; is sometimes appended to make explicit the file is a text file.</p> <h3>rw_from_fp(fp,autoclose)</h3>
<p>SDL::rw_from_fp creates a new SDL::RWOps structure from a file pointer, opened with stdio. If autoclose is nonzero, the file will be automatically closed when the SDL::RWOps structure is closed. It returns a SDL::RWOps on success or undef on error.</p>
<p>Note: This is not available under Win32, since files opened in an application on that platform cannot be used by a dynamically linked library.</p> <h3>rw_from_mem(mem,size)</h3>
<p>SDL::rw_from_mem sets up a SDL::RWOps struct based on a chunk of memory of a certain size. It returns a SDL::RWOps on success or undef on error.</p>
<p>Note: If the memory is not writable, use SDL::rw_from_const_mem instead.</p> <h3>from_const_mem</h3>
<pre>  my $rw = SDL::RWOps-&gt;from_const_mem( $image_data );
  my $rw = SDL::RWOps-&gt;from_const_mem( $image_data, $size );
</pre>
<p>&quot;from_const_mem&quot; sets up a SDL::RWOps object based on a memory area of a certain size. The $size parameter is optional. It assumes the memory area is not writable. It returns a SDL::RWOps on success or undef on error.</p> <h3><b>alloc_rw()</b></h3>
<p>alloc_rw allocates an empty, unpopulated SDL::RWOps structure. You must fill out the fields yourself. It returns a SDL::RWOps structure on success or undef on error.</p>
<p>Note: You must free any memory allocated with SDL::alloc_rw with SDL::free_rw.</p> <h3>free_rw(context)</h3>
<p>SDL::free_rw frees an SDL::RWOps structure previously allocated by SDL::alloc_rw. Only use it on memory allocated by SDL::alloc_rw. It doesn't returns anything.</p> <h3>rw_seek(ctx,offset,whence)</h3>
<p>SDL::rw_seek calls the seek function pointer in an SDL::RWOps structure. It takes the same 3 parameters as the function pointer:</p>

<pre>        1. A pointer to an SDL::RWOps structure
        2. An offset in bytes. This can be a negative value.
        3.SEEK_SET, SEEK_CUR, or SEEK_END. SEEK_SET seeks from the beginning of the file, SEEK_CUR from the current position, and SEEK_END from the end of the file.
</pre>
<p>SDL::rw_seek returns the final offset in the data source.</p> <h3>rw_tell(ctx)</h3>
<p>SDL::rw_tell performs a do-nothing seek to get the current offset in an SDL::RWOps stream ctx. It takes one parameter, a pointer to an SDL::RWOps structure. It returns the offset in the stream.</p> <h3>rw_read(ctx,ptr,size,n)</h3>
<p>SDL_RWread calls the function pointed to by an SDL::RWOps structure's read member. It takes the same 4 parameters as the function pointer:</p>

<pre>   1. A pointer to an SDL::RWOps structure
   2. A pointer to an area of memory to read data into
   3. The size of each block of memory to read
   4. The maximum number of memory blocks to read(it may read less)
</pre>
<p>It returns the number of memory blocks read, or -1 if the read failed.</p> <h3>rw_write(ctx,ptr,size,n)</h3>
<p>SDL_RWwrite calls the write function in an SDL::RWOps structure. It takes the same parameters as the write function given in the SDL::RWOps structure:</p>

<pre>   1. A pointer to an SDL::RWOps structure
   2. A pointer to an area in memory to read data from
   3. The size of the memory blocks to write
   4. The exact number of memory blocks to write
</pre>
<p>0n success, it returns the number of memory blocks you told it to write. If it couldn't write that exact number of blocks, or the write didn't work at all, it returns -1.</p> <h3>rw_close(ctx)</h3>
<p>SDL::rw_close calls the close function in an SDL::RWOps structure. It only takes one parameter, an SDL::RWOps structure. Returns 0 on success, -1 on error.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
