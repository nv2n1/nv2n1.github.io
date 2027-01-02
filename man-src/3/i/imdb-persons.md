---
title: "IMDB::Persons(3)"
name: "imdb-persons"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imdb-persons/"
description: "IMDB::Persons – Perl extension for retrieving movies persons from IMDB.com"
---

<p>IMDB::Persons – Perl extension for retrieving movies persons from IMDB.com</p> <h2>SYNOPSIS</h2>
<pre><code>        use IMDB::Persons;
        #
        # Retrieve a person information by IMDB code
        #
        my $person = new IMDB::Persons(crit =&gt; '0000129');
        or 
        #
        # Retrieve a person information by name
        #
        my $person = new IMDB::Persons(crit =&gt; 'Tom Cruise');
        or 
        #
        # Process already stored HTML page from IMDB
        #
        my $person = new IMDB::Persons(file =&gt; 'imdb.html');
        if($person-&gt;status) {
                print "Name: ".$person-&gt;name."\n";
                print "Birth Date: ".$person-&gt;date_of_birth."\n";
        } else {
                print "Something wrong: ".$person-&gt;error."!\n";
        }</code></pre><h2>DESCRIPTION</h2>
<p>IMDB::Persons allows one to retrieve an information about IMDB persons (actors, actresses, directors etc): full name, photo, date and place of birth, mini bio and filmography.</p> <h2>Object Private Methods</h2>
<dl> 
<dt><b>_init()</b></dt> 
<dd>Initialize a new object.</dd> 
<dt><b>_search_person()</b></dt> 
<dd>Implements a logic to search IMDB persons by their names.</dd>
</dl> <h2>Object Public Methods</h2>
<dl> 
<dt><b>name()</b></dt> 
<dd>Retrieve a person full name  <pre>        my $person_name = $person-&gt;name();
    </pre> </dd> 
<dt><b>mini_bio()</b></dt> 
<dd>Returns a mini bio for specified IMDB person  <pre>        my $mini_bio = $person-&gt;mini_bio();
    </pre> </dd> 
<dt><b>date_of_birth()</b></dt> 
<dd>Returns a date of birth of IMDB person in format 'day' 'month caption' 'year':  <pre>        my $d_birth = $person-&gt;date_of_birth();
    </pre> </dd> 
<dt><b>place_of_birth()</b></dt> 
<dd>Returns a name of place of the birth  <pre>        my $place = $person-&gt;place_of_birth();
    </pre> </dd> 
<dt><b>photo()</b></dt> 
<dd>Return a path to the person's photo  <pre>        my $photo = $person-&gt;photo();
    </pre> </dd> 
<dt><b>filmography()</b></dt> 
<dd>Returns a person's filmography as a hash of arrays with following structure:  <pre>        my $fg = $person-&gt;filmography();
        __DATA__
        $fg = {
                'Section' =&gt; [
                        {       title   =&gt; 'movie title', 
                                role    =&gt; 'person role', 
                                year    =&gt; 'year of movie production',
                                code    =&gt; 'IMDB code of movie',        
                        }
                ];
        }
    </pre> <p>The section can be In Development, Actor, Self, Thanks, Archive Footage, Producer etc.</p> </dd> 
<dt><b>genres()</b></dt> 
<dd>Retrieve a list of movie genres for specified person:  <pre>        my $genres = $persons-&gt;genres;
    </pre> </dd> 
<dt><b>plot_keywords()</b></dt> 
<dd>Retrieve a list of keywords for movies where specified person plays:  <pre>        my $keywords = $persons-&gt;plot_keywords;
    </pre> </dd>
</dl> <h2>EXPORTS</h2>
<p>No Matches.=head1 BUGS</p>
<p>Please, send me any found bugs by email: stepanov.michael@gmail.com.</p> <h2>SEE ALSO</h2>
<p>IMDB::Film IMDB::BaseClass WWW::Yahoo::Movies HTML::TokeParser</p> <h2>AUTHOR</h2>
<p>Mikhail Stepanov AKA nite_man (stepanov.michael@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2007, Mikhail Stepanov. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
