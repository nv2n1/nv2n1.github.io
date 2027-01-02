---
title: "Transmission::Torrent(3)"
name: "transmission-torrent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-torrent/"
description: "Transmission::Torrent – Transmission torrent object"
---

<p>Transmission::Torrent – Transmission torrent object</p> <h2>DESCRIPTION</h2>
<p>See &quot;3.2 Torrent Mutators&quot; and &quot;3.3 Torrent accessors&quot; from &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p>
<p>This class handles data related to a torrent known to Transmission.</p> <h2>SEE ALSO</h2>
<p>Transmission::AttributeRole</p> <h2>ATTRIBUTES</h2> <h3>id</h3>
<pre> $id = $self-&gt;id;
</pre>
<p>Returns the id that identifies this torrent in transmission.</p> <h3>bandwidth_priority</h3>
<pre> $self-&gt;bandwidth_priority($num);
</pre>
<p>This torrent's bandwidth.</p> <h3>download_limit</h3>
<pre> $self-&gt;download_limit($num);
</pre>
<p>Maximum download speed (in K/s).</p> <h3>download_limited</h3>
<pre> $self-&gt;download_limited($bool);
</pre>
<p>True if &quot;downloadLimit&quot; is honored.</p> <h3>honors_session_limits</h3>
<pre> $self-&gt;honors_session_limits($bool);
</pre>
<p>True if session upload limits are honored.</p> <h3>location</h3>
<pre> $self-&gt;location($str);
</pre>
<p>New location of the torrent's content</p> <h3>peer_limit</h3>
<pre> $self-&gt;peer_limit($num);
</pre>
<p>Maximum number of peers</p> <h3>seed_ratio_limit</h3>
<pre> $self-&gt;seed_ratio_limit($num);
</pre>
<p>Session seeding ratio.</p> <h3>seed_ratio_mode</h3>
<pre> $self-&gt;seed_ratio_mode($num);
</pre>
<p>Which ratio to use. See tr_ratiolimit.</p> <h3>upload_limit</h3>
<pre> $self-&gt;upload_limit($num);
</pre>
<p>Maximum upload speed (in K/s)</p> <h3>upload_limited</h3>
<pre> $self-&gt;upload_limited($bool);
</pre>
<p>True if &quot;upload_limit&quot; is honored</p> <h3>activity_date</h3>
<pre> $num = $self-&gt;activity_date;
</pre> <h3>added_date</h3>
<pre> $num = $self-&gt;added_date;
</pre> <h3>bandwidth_priority</h3>
<pre> $num = $self-&gt;bandwidth_priority;
</pre> <h3>comment</h3>
<pre> $str = $self-&gt;comment;
</pre> <h3>corrupt_ever</h3>
<pre> $num = $self-&gt;corrupt_ever;
</pre> <h3>creator</h3>
<pre> $str = $self-&gt;creator;
</pre> <h3>date_created</h3>
<pre> $num = $self-&gt;date_created;
</pre> <h3>desired_available</h3>
<pre> $num = $self-&gt;desired_available;
</pre> <h3>done_date</h3>
<pre> $num = $self-&gt;done_date;
</pre> <h3>download_dir</h3>
<pre> $str = $self-&gt;download_dir;
</pre> <h3>downloaded_ever</h3>
<pre> $num = $self-&gt;downloaded_ever;
</pre> <h3>downloaders</h3>
<pre> $num = $self-&gt;downloaders;
</pre> <h3>download_limit</h3>
<pre> $num = $self-&gt;download_limit;
</pre> <h3>download_limited</h3>
<pre> $bool = $self-&gt;download_limited;
</pre> <h3>error</h3>
<pre> $num = $self-&gt;error;
</pre> <h3>error_string</h3>
<pre> $str = $self-&gt;error_string;
</pre> <h3>eta</h3>
<pre> $num = $self-&gt;eta;
</pre> <h3>hash_str</h3>
<pre> $str = $self-&gt;hash_string;
</pre> <h3>have_unchecked</h3>
<pre> $num = $self-&gt;have_unchecked;
</pre> <h3>have_valid</h3>
<pre> $num = $self-&gt;have_valid;
</pre> <h3>honors_session_limits</h3>
<pre> $bool = $self-&gt;honors_session_limits;
</pre> <h3>is_private</h3>
<pre> $bool = $self-&gt;is_private;
</pre> <h3>leechers</h3>
<pre> $num = $self-&gt;leechers;
</pre> <h3>left_until_done</h3>
<pre> $num = $self-&gt;left_until_done;
</pre> <h3>manual_announce_time</h3>
<pre> $num = $self-&gt;manual_announce_time;
</pre> <h3>max_connected_peers</h3>
<pre> $num = $self-&gt;max_connected_peers;
</pre> <h3>name</h3>
<pre> $str = $self-&gt;name;
</pre> <h3>peer</h3>
<pre> $num = $self-&gt;peer;
</pre> <h3>peers_connected</h3>
<pre> $num = $self-&gt;peers_connected;
</pre> <h3>peers_getting_from_us</h3>
<pre> $num = $self-&gt;peers_getting_from_us;
</pre> <h3>peers_known</h3>
<pre> $num = $self-&gt;peers_known;
</pre> <h3>peers_sending_to_us</h3>
<pre> $num = $self-&gt;peers_sending_to_us;
</pre> <h3>percent_done</h3>
<pre> $num = $self-&gt;percent_done;
</pre> <h3>pieces</h3>
<pre> $str = $self-&gt;pieces;
</pre> <h3>piece_count</h3>
<pre> $num = $self-&gt;piece_count;
</pre> <h3>piece_size</h3>
<pre> $num = $self-&gt;piece_size;
</pre> <h3>rate_download</h3>
<pre> $num = $self-&gt;rate_download;
</pre> <h3>rate_upload</h3>
<pre> $num = $self-&gt;rate_upload;
</pre> <h3>recheck_progress</h3>
<pre> $num = $self-&gt;recheck_progress;
</pre> <h3>seeders</h3>
<pre> $num = $self-&gt;seeders;
</pre> <h3>seed_ratio_limit</h3>
<pre> $num = $self-&gt;seed_ratio_limit;
</pre> <h3>seed_ratio_mode</h3>
<pre> $num = $self-&gt;seed_ratio_mode;
</pre> <h3>size_when_done</h3>
<pre> $num = $self-&gt;size_when_done;
</pre> <h3>start_date</h3>
<pre> $num = $self-&gt;start_date;
</pre> <h3>status</h3>
<pre> $str = $self-&gt;status;
</pre> <h3>swarm_speed</h3>
<pre> $num = $self-&gt;swarm_speed;
</pre> <h3>times_completed</h3>
<pre> $num = $self-&gt;times_completed;
</pre> <h3>total_size</h3>
<pre> $num = $self-&gt;total_size;
</pre> <h3>torrent_file</h3>
<pre> $str = $self-&gt;torrent_file;
</pre> <h3>uploaded_ever</h3>
<pre> $num = $self-&gt;uploaded_ever;
</pre> <h3>upload_limit</h3>
<pre> $num = $self-&gt;upload_limit;
</pre> <h3>upload_limited</h3>
<pre> $bool = $self-&gt;upload_limited;
</pre> <h3>upload_ratio</h3>
<pre> $num = $self-&gt;upload_ratio;
</pre> <h3>webseeds_sending_to_us</h3>
<pre> $num = $self-&gt;webseeds_sending_to_us;
</pre> <h3>files</h3>
<pre> $array_ref = $self-&gt;files;
 $self-&gt;clear_files;
</pre>
<p>Returns an array of Transmission::Torrent::Files.</p> <h2>METHODS</h2> <h3>BUILDARGS</h3>
<pre> $hash_ref = $self-&gt;BUILDARGS(\%args);
</pre>
<p>Convert keys in %args from &quot;CamelCase&quot; to &quot;camel_case&quot;.</p> <h3>read</h3>
<pre> $bool = $self-&gt;read('id', 'name', 'eta');
</pre>
<p>This method will refresh all requested attributes in one RPC request, while calling one and one attribute, results in one-and-one request.</p> <h3>read_all</h3>
<pre> $bool = $self-&gt;read_all;
</pre>
<p>Similar to &quot;read&quot;, but requests all attributes.</p> <h3>start</h3>
<p>See <b>Transmission::Client::start()</b>.</p> <h3>stop</h3>
<p>See <b>Transmission::Client::stop()</b>.</p> <h3>verify</h3>
<p>See <b>Transmission::Client::verify()</b>.</p> <h3>move</h3>
<pre> $bool = $self-&gt;move($path);
</pre>
<p>Will move the torrent content to $path.</p> <h3>write_wanted</h3>
<pre> $bool = $self-&gt;write_wanted;
</pre>
<p>Will write &quot;wanted&quot; information from &quot;files&quot; to transmission.</p> <h3>write_priority</h3>
<pre> $bool = $self-&gt;write_priority;
</pre>
<p>Will write &quot;priorty&quot; information from &quot;files&quot; to transmission.</p>  <h2>AUTHOR</h2>
<p>See Transmission::Client.</p>
