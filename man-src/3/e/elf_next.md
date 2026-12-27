---
title: "elf_next(3)"
name: "elf_next"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_next/"
description: "elf_next – advance an ELF descriptor to the next archive member"
---

<p>elf_next – advance an ELF descriptor to the next archive member</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Cmd elf_next(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>Advance an ELF descriptor associated with an archive file to the next available archive member.</p>

<p>ELF descriptors initialized from an archive file can be used to retrieve ELF descriptors for archive members one at a time using <b>elf_begin</b>(3). <b>elf_next</b>(3) updates the archive descriptor so that <b>elf_begin</b>(3) returns the ELF descriptor of the next member of the archive. See the <b>EXAMPLES</b> section below.</p>
 <h2>RETURN VALUE</h2>
<p>If <i>elf</i> refers to an archive member, update the state of the parent archive ELF descriptor associated with <i>elf</i> so that the next archive member can be retrieved with <b>elf_begin</b>(3). Return the <b>Elf_Cmd</b> that was used with <b>elf_begin</b>(3) to initialize <i>elf</i>.</p>

<p>If <i>elf</i> was not initialized from an archive file or there are no more archive members, <b>elf_next</b>(3) returns <b>ELF_C_NULL.</b></p>
 <h2>EXAMPLES</h2>
<pre>  /* Open the archive.  */
  fd = open (archive_name, O_RDONLY);
  if (fd == -1)
    {
      printf (&quot;cannot open archive file `%s'&quot;, fname);
      exit (1);
    }
  /* Set the ELF version.  */
  elf_version (EV_CURRENT);
  /* Create an ELF descriptor for the archive.  */
  cmd = ELF_C_READ;
  elf = elf_begin (fd, cmd, NULL);
  if (elf == NULL)
    {
      printf (&quot;cannot create ELF descriptor: %s\n&quot;, elf_errmsg (-1));
      exit (1);
    }
  /* Verify this is a descriptor for an archive.  */
  if (elf_kind (elf) != ELF_K_AR)
    {
      printf (&quot;`%s' is not an archive\n&quot;, fname);
      exit (1);
    }
  /* Get the members of the archive one after the other.  */
  while ((subelf = elf_begin (fd, cmd, elf)) != NULL)
    {
      /* Process subelf here */
      [...]
      /* elf_next updates elf, the parent archive, so that the next call
         to elf_begin returns the next archive member.  */
      cmd = elf_next (subelf);
      if (elf_end (subelf) != 0)
        {
          printf (&quot;error while freeing sub-ELF descriptor: %s\n&quot;,
                  elf_errmsg (-1));
          exit (1);
        }
    }
  elf_end (elf);
  close (fd);</pre>
 <h2>SEE ALSO</h2>
<p><b>elf_begin</b>(3), <b>elf_rand</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_next ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
