---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitFiletest_f(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitfiletest_f"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitfiletest_f/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitFiletest_f – don't use the -f file test"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitFiletest_f – don't use the -f file test</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to use the &quot;-f&quot; file test because doing so is usually wrong or unnecessarily restrictive. On that basis this policy is under the &quot;bugs&quot; theme and medium severity, see &quot;POLICY THEMES&quot; in Perl::Critic.</p>
<dl> 
<dt>&quot;-f&quot; is not the opposite of &quot;-d&quot;</dt> 
<dd>If you're traversing a tree and want to distinguish files from directories to descend into, then &quot;-d&quot; should be used so device files or named pipes can be processed.  <pre>    if (-f $filename) {      # bad
      process ($filename);
    } else {
      descend ($filename);
    }
    if (-d $filename) {      # better
      descend ($filename);
    } else {
      process ($filename);
    }
    </pre> </dd> 
<dt>&quot;-f&quot; doesn't mean readable/writable/seekable</dt> 
<dd>Char specials and named pipes are perfectly good for reading and writing, and char specials can support seeking. Demanding &quot;-f&quot; is an unnecessary restriction. You might only ever use ordinary files normally, but there's no need to prevent someone else running it on a tape drive, <i>/dev/null</i>, etc. You always have to test each seek() etc for success anyway, and that will tell you if a file is seekable.  <pre>    seek HANDLE, 123, 0
      or die &quot;Cannot seek: $!&quot;;
    </pre> </dd> 
<dt>&quot;-e&quot; is better than &quot;-f&quot;</dt> 
<dd>A few inflexible functions or operations may not have good &quot;file not found&quot; behaviour and may force you to check for a file before invoking. Using &quot;-e&quot; is better than &quot;-f&quot; since as described above it doesn't unnecessarily disallow device files.  <pre>    if (-f $filename) {      # bad
      require $filename;
    }
    if (-e $filename) {      # better
      require $filename;
    }
    </pre> </dd> 
<dt>&quot;-f&quot; before opening is a race condition</dt> 
<dd>Testing a filename before opening is bad. Any test before opening is useless because the file can change or be removed in between the test and the open (&quot;-X&quot; in perlfunc, and &quot;Consider this carefully&quot; in filetest, note this about &quot;-r&quot; etc too).  <pre>    if (-f $filename) {               # bad
      open HANDLE, '&lt;', $filename
    }
    </pre> <p>If you want to know if the file can be opened then open the file! The error return from open() must be checked, so a test beforehand only duplicates that, and is an opportunity to wrongly presume what the system or the user's permissions can or can't do.</p> <p>When opening, &quot;ENOENT&quot; will say if there was no such file, or &quot;EISDIR&quot; if it's in fact a directory.</p>  <pre>    if (! open HANDLE, '&lt;', $filename) {  # better
      if ($! == POSIX::ENOENT()) {
        ...
      }
    }
    </pre> <p>If you really do want to enquire into the nature of the file, in order to only accept ordinary files, then open first and &quot;-f&quot; on the handle. But that's unusual except for an archiving or backup program.</p> <p>Incidentally, the error message in $! is normally the best thing to print. It can be slightly technical, but its wording will at least be familiar from other programs and is translated into the user's locale language.</p> </dd>
</dl> <h3>Disabling</h3>
<p>Most uses of &quot;-f&quot; tend to shell script style code written in Perl. In the shell, it's usually not possible to do better than such tests (though &quot;-d&quot; or &quot;-e&quot; are still generally better than &quot;-f&quot;), but Perl can do the right thing.</p>
<p>A blanket prohibition like this policy is harsh, but is meant as a building block or at least to make you think carefully whether &quot;-f&quot; is really right. As always you can disable &quot;ProhibitFiletest_f&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-ValuesAndExpressions::ProhibitFiletest_f]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, &quot;open&quot; in perlfunc, &quot;ERRNO&quot; in POSIX, Errno, <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses&gt;.</p>
