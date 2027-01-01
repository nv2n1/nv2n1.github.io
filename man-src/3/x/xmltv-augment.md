---
title: "XMLTV::Augment(3)"
name: "xmltv-augment"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-augment/"
description: "XMLTV::Augment – Augment XMLTV listings files with automatic and user-defined rules."
---

<p>XMLTV::Augment – Augment XMLTV listings files with automatic and user-defined rules.</p> <h2>DESCRIPTION</h2>
<p>Augment an XMLTV xml file by applying corrections (&quot;fixups&quot;) to programmes matching defined criteria (&quot;rules&quot;).</p>
<p>Two types of rules are actioned: (i) automatic, (ii) user-defined.</p>
<p>Automatic rules use pre-programmed input and output to modify the input programmes. E.g. removing a &quot;title&quot; where it is repeated in a &quot;sub-title&quot; (e.g. &quot;Horizon&quot; / &quot;Horizon: Star Wars&quot;), or trying to identify and extract series/episode numbers from the programme&quot;s title, sub-title or description.</p>
<p>User-defined rules use the content of a &quot;rules&quot; file which allows programmes matching certain user-defined criteria to be corrected/enhanced with the user data supplied (e.g. adding/changing categories for all episodes of &quot;Horizon&quot;, or fixing misspellings in titles, etc.)</p>
<p>By setting appropriate options in the &quot;config&quot; file, the &quot;rules&quot; file can be automatically downloaded using XMLTV::Supplement.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>setEncoding</b></dt> 
<dd>Set the assumed encoding of the rules file.</dd> 
<dt><b>inputChannel</b></dt> 
<dd>Store each channel found in the input programmes file for later processing by &quot;stats&quot;.</dd> 
<dt><b>augmentProgramme</b></dt> 
<dd>Augment a programme using (i) pre-determined rules and (ii) user-defined rules. Which rules are processed is determined by the options set in the &quot;config&quot; file.</dd> 
<dt><b>printInfo</b></dt> 
<dd>Print the lists of actions taken and suggestions for further fixups.</dd> 
<dt><b>end</b></dt> 
<dd>Do any final processing before exit (e.g. close the log file if necessary).</dd>
</dl> <h2>INSTANTIATION</h2>
<pre>    new XMLTV::Augment( { ...parameters...} );
</pre>
<p>Possible parameters: <br/> rule =&gt; filename of file containing fixup rules (if omitted then no user-defined rules will be actioned) (overrides auto-fetch Supplement if that is defined; see sample options file) <br/> config =&gt; filename of config file to read (if omitted then no config file will be used) <br/> encoding =&gt; assumed encoding of the rules file (default = UTF-8) <br/> stats =&gt; whether to print the audit stats in the log (values = 0,1) (default = 1) <br/> log =&gt; filename of output log <br/> debug =&gt; debug level (values 0-10) (default = no debug) <br/> note debug level &gt; 3 is not likely to be of much use unless you are developing code</p> <h2>TYPICAL USAGE</h2>
<pre> 1) Create the XMLTV::Augment object
 2) Pass each channel to inputChannel()
 3) Pass each programme to augmentProgramme()
 4) Tidy up using printInfo() &amp; end()
        #instantiate the object
        my $augment = new XMLTV::Augment(
                  &quot;rule&quot;       =&gt; &quot;myrules.txt&quot;,
                  &quot;config&quot;     =&gt; &quot;myconfig.txt&quot;,
                  &quot;log&quot;        =&gt; &quot;augment.log&quot;,
                  );
        die &quot;failed to create XMLTV::Augment object&quot; if !$augment;
        for each channel... {
          # store the channel details
          $augment-&gt;inputChannel( $ch );
        }
        for each programme... {
          # augmentProgramme will now do any requested processing of the input xml
          $prog = $augment-&gt;augmentProgramme( $prog );
        }
        # log the stats
        $augment-&gt;printInfo();
        # close the log file if necessary
        $augment-&gt;end();
</pre>
<p>Note: you are responsible for reading/writing to the XMLTV .xml file; the package will not do that for you.</p> <h2>RULES</h2>
<dl> 
<dt><b>remove_duplicated_new_title_in_ep</b></dt> 
<dd>Rule #A1 <p>Remove &quot;New $title :&quot; from &lt;sub-title&gt;</p>  <pre>  If sub-title starts with &quot;New&quot; + &lt;title&gt; + separator, then it will be removed from the sub-title
  &quot;separator&quot; can be any of .,:;-
  in : &quot;Antiques Roadshow / New Antiques Roadshow: Doncaster&quot;
  out: &quot;Antiques Roadshow / Doncaster&quot;
    </pre> </dd> 
<dt><b>remove_duplicated_title_and_ep_in_ep</b></dt> 
<dd>Rule #A2 <p>Remove duplicated programme title *and* episode from &lt;sub-title&gt;</p>  <pre>  If sub-title starts with &lt;title&gt; + separator + &lt;episode&gt; + separator + &lt;episode&gt;, then it will be removed from the sub-title
  &quot;separator&quot; can be any of .,:;-
  in : &quot;Antiques Roadshow / Antiques Roadshow: Doncaster: Doncaster&quot;
  out: &quot;Antiques Roadshow / Doncaster&quot;
    </pre> </dd> 
<dt><b>remove_duplicated_title_in_ep</b></dt> 
<dd>Rule #A3 <p>Remove duplicated programme title from &lt;sub-title&gt;</p>  <pre>  i) If sub-title starts with &lt;title&gt; + separator, then it will be removed from the sub-title
  ii) If sub-title ends with separator + &lt;title&gt;, then it will be removed from the sub-title
  iii) If sub-title starts with &lt;title&gt;(...), then the sub-title will be set to the text in brackets
  iv) If sub-title equals &lt;title&gt;, then the sub-title will be removed
  &quot;separator&quot; can be any of .,:;-
  in : &quot;Antiques Roadshow / Antiques Roadshow: Doncaster&quot;
  out: &quot;Antiques Roadshow / Doncaster&quot;
  in : &quot;Antiques Roadshow / Antiques Roadshow (Doncaster)&quot;
  out: &quot;Antiques Roadshow / Doncaster&quot;
  in : &quot;Antiques Roadshow / Antiques Roadshow&quot;
  out: &quot;Antiques Roadshow / &quot;
    </pre> </dd> 
<dt><b>update_premiere_repeat_flags_from_desc</b></dt> 
<dd>Rule #A4 <p>Set the &lt;premiere&gt; element and remove any &lt;previously-shown&gt; element if &lt;desc&gt; starts with &quot;Premiere.&quot; or &quot;New series&quot;. Remove the &quot;Premiere.&quot; text. Set the &lt;previously-shown&gt; element and remove any &lt;premiere&gt; element if &lt;desc&gt; starts with &quot;Another chance&quot; or &quot;Rerun&quot; or &quot;Repeat&quot;</p> </dd> 
<dt><b>check_potential_numbering_in_text</b></dt> 
<dd>Rule #A5 <p>Check for potential series, episode and part numbering in the title, episode and description fields.</p> </dd> 
<dt><b>extract_numbering_from_title</b></dt> 
<dd>Rule #A5.1 <p>Extract series/episode numbering found in &lt;title&gt;.</p> </dd> 
<dt><b>extract_numbering_from_episode</b></dt> 
<dd>Rule #A5.2 <p>Extract series/episode numbering found in &lt;sub-title&gt;.</p> </dd> 
<dt><b>extract_numbering_from_desc</b></dt> 
<dd>Rule #A5.3 <p>Extract series/episode numbering found in &lt;desc&gt;.</p> </dd> 
<dt><b>make_episode_from_part_numbers</b></dt> 
<dd>Rule #A5.4 <p>If no &lt;sub-title&gt; then make one from &quot;part&quot; numbers.</p>  <pre>  in : &quot;Panorama / &quot;  desc = &quot;Part 1/2...&quot;
  out: &quot;Panorama / Part 1 of 2&quot;
    </pre> </dd> 
<dt><b>process_user_rules</b></dt> 
<dd>Rule #user <p>Process programme against user-defined fixups</p> <p>The individual rules each have their own option to run or not; consider this like an on/off switch for all of them. I.e. if this option is off then no user rules will be run (irrespective of any other option flags).</p> </dd> 
<dt><b>process_non_title_info</b></dt> 
<dd>Rule #1 <p>Remove specified non-title text from &lt;title&gt;.</p>  <pre>  If title starts with text + separator, then it will be removed from the title
  &quot;separator&quot; can be any of :;-
  rule: 1|Python Night
  in : &quot;Python Night: Monty Python - Live at the Hollywood Bowl / &quot;
  out: &quot;Monty Python - Live at the Hollywood Bowl / &quot;
    </pre> </dd> 
<dt><b>process_demoted_titles</b></dt> 
<dd>Rule #11 <p>Promote demoted title from &lt;sub-title&gt; to &lt;title&gt;.</p>  <pre>  If title matches, and sub-title starts with text then remove matching text from sub-title and move it into the title.
  Any text after 'separator' in the sub-title is preserved. 'separator' can be any of .,:;-
  rule: 11|Blackadder~Blackadder II
  in : &quot;Blackadder / Blackadder II: Potato&quot;
  out: &quot;Blackadder II / Potato&quot;
    </pre> </dd> 
<dt><b>process_replacement_titles_desc</b></dt> 
<dd>Rule #10 <p>Replace specified &lt;title&gt; / &lt;sub-title&gt; with title/episode pair supplied using &lt;desc&gt;.</p>  <pre>  If title &amp; sub-title match supplied data, then replace &lt;title&gt; and &lt;sub-title&gt; with new data supplied.
  rule: 10|Which Doctor~~Gunsmoke~Which Doctor~Festus and Doc go fishing, but are captured by a family that is feuding with the Haggens.
  in : &quot;Which Doctor / &quot; desc&gt; = &quot;  Festus and Doc go fishing, but are captured by a family that is feuding with the Haggens. ...&quot;
  out: &quot;Gunsmoke / Which Doctor&quot;
    </pre> </dd> 
<dt><b>process_replacement_titles_episodes</b></dt> 
<dd>Rule #8 <p>Replace specified &lt;title&gt; / &lt;sub-title&gt; with title/episode pair supplied.</p>  <pre>  If title &amp; sub-title match supplied data, then replace &lt;title&gt; and &lt;sub-title&gt; with new data supplied.
  rule: 8|Top Gear USA Special~Detroit~Top Gear~USA Special
  in : &quot;Top Gear USA Special / Detroit&quot;
  out: &quot;Top Gear / USA Special&quot;
  rule: 8|Top Gear USA Special~~Top Gear~USA Special
  in : &quot;Top Gear USA Special / &quot;
  out: &quot;Top Gear / USA Special&quot;
    or
  in : &quot;Top Gear USA Special / 1/6.&quot;
  out: &quot;Top Gear / 1/6. USA Special&quot;
    </pre> </dd> 
<dt><b>process_mixed_title_subtitle</b></dt> 
<dd>Rule #2 <p>Extract sub-title from &lt;title&gt;.</p>  <pre>  If title starts with text + separator, then the text after it will be moved into the sub-title
  &quot;separator&quot; can be any of :;-
  rule: 2|Blackadder II
  in : &quot;Blackadder II: Potato / &quot;
  out: &quot;Blackadder II / Potato&quot;
    </pre> </dd> 
<dt><b>process_mixed_subtitle_title</b></dt> 
<dd>Rule #3 <p>Extract sub-title from &lt;title&gt;.</p>  <pre>  If title ends with separator + text, then the text before it will be moved into the sub-title
  &quot;separator&quot; can be any of :;-
  rule: 3|Storyville
  in : &quot;Kings of Pastry :Storyville / &quot;
  out: &quot;Storyville / Kings of Pastry&quot;
    </pre> </dd> 
<dt><b>process_reversed_title_subtitle</b></dt> 
<dd>Rule #4 <p>Reverse &lt;title&gt; and &lt;sub-title&gt;</p>  <pre>  If sub-title matches the rule's text, then swap the title and sub-title
  rule: 4|Storyville
  in : &quot;Kings of Pastry / Storyville&quot;
  out: &quot;Storyville / Kings of Pastry&quot;
    </pre> </dd> 
<dt><b>process_replacement_titles</b></dt> 
<dd>Rule #5 <p>Replace &lt;title&gt; with supplied text.</p>  <pre>  If title matches the rule's text, then use the replacement text supplied
  rule: 5|A Time Team Special~Time Team
  in : &quot;A Time Team Special / Doncaster&quot;
  out: &quot;Time Team / Doncaster&quot;
    </pre> <p>This is the one which you will probably use most. It can be used to fix most incorrect titles - e.g. spelling mistakes; punctuation; character case; etc.</p> </dd> 
<dt><b>process_subtitle_remove_text</b></dt> 
<dd>Rule #13 <p>Remove specified text from &lt;sub-title&gt; for a given &lt;title&gt;.</p>  <pre>  If sub-title starts with text + separator, or ends with separator + text,
  then it will be removed from the sub-title.
  &quot;separator&quot; can be any of .,:;- and is optional.
  rule: 13|Time Team~A Time Team Special
  in : &quot;Time Team / Doncaster : A Time Team Special &quot;
  out: &quot;Time Team / Doncaster&quot;
    </pre> </dd> 
<dt><b>process_replacement_episodes</b></dt> 
<dd>Rule #7 <p>Replace &lt;sub-title&gt; with supplied text.</p>  <pre>  If sub-title matches the rule's text, then use the replacement text supplied
  rule: 7|Time Team~Time Team Special: Doncaster~Doncaster
  in : &quot;Time Team / Time Team Special: Doncaster&quot;
  out: &quot;Time Team / Doncaster&quot;
    </pre> </dd> 
<dt><b>process_replacement_ep_from_desc</b></dt> 
<dd>Rule #9 <p>Replace &lt;sub-title&gt; with supplied text when the &lt;desc&gt; matches that given.</p>  <pre>  If sub-title matches the rule's text, then use the replacement text supplied
  rule: 9|Heroes of Comedy~The Goons~The series celebrating great British comics pays tribute to the Goons.
  in : &quot;Heroes of Comedy / &quot;
  out: &quot;Heroes of Comedy / The Goons&quot;
    or
  in : &quot;Heroes of Comedy / Spike Milligan&quot;
  out: &quot;Heroes of Comedy / The Goons&quot;
    </pre> </dd> 
<dt><b>process_replacement_genres</b></dt> 
<dd>Rule #6 <p>Replace &lt;category&gt; with supplied text.</p>  <pre>  If title matches the rule's text, then use the replacement category(-ies) supplied
  (note ALL existing categories are replaced)
  rule: 6|Antiques Roadshow~Entertainment~Arts~Shopping
  in : &quot;Antiques Roadshow / &quot; category &quot;Reality&quot;
  out: &quot;Antiques Roadshow / &quot; category &quot;Entertainment&quot; + &quot;Arts&quot; + &quot;Shopping&quot;
    </pre> <p>You can specify a wildcard with the title by using %% which represents any number of characters. So for example &quot;News%%&quot; will match &quot;News&quot;, &quot;News and Weather&quot;, &quot;Newsnight&quot;, etc. But be careful; &quot;%%News%%&quot; will also match &quot;John Craven's Newsround&quot;, &quot;Eurosport News&quot;, &quot;Election Newsroom Live&quot;, &quot;Have I Got News For You&quot;, &quot;Scuzz Meets Jason Newsted&quot;, etc.</p> </dd> 
<dt><b>process_replacement_film_genres</b></dt> 
<dd>Rule #12 <p>Replace &quot;Film&quot;/&quot;Films&quot; &lt;category&gt; with supplied text.</p>  <pre>  If title matches the rule's text and the prog has category &quot;Film&quot; or &quot;Films&quot;, then use the replacement category(-ies) supplied
  (note ALL categories are replaced, not just &quot;Film&quot;)
  rule: 12|The Hobbit Special~Entertainment~Interview
  in : &quot;The Hobbit Special / &quot; category &quot;Film&quot; + &quot;Drama&quot;
  out: &quot;The Hobbit Special / &quot; category &quot;Entertainment&quot; + &quot;Interview&quot;
    </pre> </dd> 
<dt><b>process_translate_genres</b></dt> 
<dd>Rule #14 <p>Replace &lt;category&gt; with supplied value(s).</p>  <pre>  If category matches one found in the prog, then replace it with the category(-ies) supplied
  (note any other categories are left alone)
  rule: 14|Soccer~Football
  in : &quot;Leeds v Arsenal&quot; category &quot;Soccer&quot;
  out: &quot;Leeds v Arsenal&quot; category &quot;Football&quot;
  rule: 14|Adventure/War~Action Adventure~War
  in : &quot;Leeds v Arsenal&quot; category &quot;Adventure/War&quot;
  out: &quot;Leeds v Arsenal&quot; category &quot;Action Adventure&quot; + &quot;War&quot;
    </pre> </dd> 
<dt><b>process_add_genres_to_channel</b></dt> 
<dd>Rule #15 <p>Add a category to all programmes on a specified channel.</p>  <pre>  If channel matches this prog, the add the supplied category(-ies) to the programme
  (note any other categories are left alone)
  rule: 15|travelchannel.co.uk~Travel
  in : &quot;World's Greatest Motorcycle Rides&quot; category &quot;Motoring&quot;
  out: &quot;World's Greatest Motorcycle Rides&quot; category &quot;Motoring&quot; + &quot;Travel&quot;
  rule: 15|cnbc.com~News~Business
  in : &quot;Investing in India&quot; category &quot;&quot;
  out: &quot;Investing in India&quot; category &quot;News&quot; + &quot;Business&quot;
    </pre> <p>You should be very careful with this one as it will add the category you specify to EVERY programme broadcast on that channel. This may not be what you always want (e.g. Teleshopping isn't really &quot;music&quot; even if it is on MTV!)</p> </dd> 
<dt><b>process_remove_numbering_from_programmes</b></dt> 
<dd>Rule #16 <p>Remove episode numbering from a given programme title (on an optionally-specified channel).</p>  <pre>  If title matches the one in the prog, all programme numbering for the programme
  is removed, on any channel. An optional channel identifier can be provided to
  restrict the removal of programme numbering to the given channel.
  rule: 16|Bedtime Story
  in : &quot;CBeebies Bedtime Story&quot; episode-num &quot;.700.&quot;
  out: &quot;CBeebies Bedtime Story&quot; episode-num &quot;&quot;
  rule: 16|CBeebies Bedtime Story~cbeebies.bbc.co.uk
  in : &quot;CBeebies Bedtime Story&quot; episode-num &quot;.700.&quot;
  out: &quot;CBeebies Bedtime Story&quot; episode-num &quot;&quot;
    </pre> <p>Remember to specify the optional channel limiter if you have good programme numbering for a given programme title on some channels but not others.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Geoff Westcott, honir.at.gmail.dot.com, Dec. 2014.</p>
<p>This code is based on the &quot;fixup&quot; method/code defined in tv_grab_uk_rt grabber and credit is given to the author Nick Morrott.</p>
