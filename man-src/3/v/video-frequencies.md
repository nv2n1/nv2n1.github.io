---
title: "Video::Frequencies(3)"
name: "video-frequencies"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-frequencies/"
description: "Video::Frequencies – Many, many frequency constants and lists."
---

<p>Video::Frequencies – Many, many frequency constants and lists.</p> <h2>SYNOPSIS</h2>
<pre><code>   use Video::Frequencies;
   while (my($name,$list) = each %CHANLIST) {
      print "$name\n";
      while (my($channel,$freq) = each %$list) {
         printf "   %-4s %9d\n", $channel, $freq;
      }
      print "\n";
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module exports (yes, exports!) frequency constants as well as hashes with channel =&gt; frequency relations for digital and analog video and audio broadcast. Another, shorter way to put it is &quot;worldwide channel/frequency list&quot;. All frequencies are given in kHz.</p>
<p>It's a good idea to use &quot;perldoc -m Video::Frequencies&quot; to get an idea on how the various constants and lists look like.</p> <h2>Exported Audio Carrier Frequencies</h2>
<pre>   NTSC_AUDIO_CARRIER
   PAL_AUDIO_CARRIER_I
   PAL_AUDIO_CARRIER_BGHN
   PAL_AUDIO_CARRIER_MN
   PAL_AUDIO_CARRIER_D
   SEACAM_AUDIO_DKK1L
   SEACAM_AUDIO_BG      
   NICAM728_PAL_BGH
   NICAM728_PAL_I
</pre>
<p>NICAM 728 32-kHz, 14-bit digital stereo audio is transmitted in 1ms frames containing 8 bits frame sync, 5 bits control, 11 bits additional data, and 704 bits audio data. The bit rate is reduced by transmitting only 10 bits plus parity of each 14 bit sample, the largest sample in a frame determines which 10 bits are transmitted. The parity bits for audio samples also specify the scaling factor used for that channel during that frame. The companded audio data is interleaved to reduce the influence of dropouts and the whole frame except for sync bits is scrambled for spectrum shaping. Data is modulated using QPSK, at below following subcarrier freqs</p> <h2>Broadcast Format by Country</h2>
<dl> 
<dt>(M) NTSC</dt> 
<dd>Antigua, Aruba, Bahamas, Barbados, Belize, Bermuda, Bolivia, Burma, Canada, Chile, Colombia, Costa Rica, Cuba, Curacao, Dominican Republic, Ecuador, El Salvador, Guam Guatemala, Honduras, Jamaica, Japan, South Korea, Mexico, Montserrat, Myanmar, Nicaragua, Panama, Peru, Philippines, Puerto Rico, St Christopher and Nevis, Samoa, Suriname, Taiwan, Trinidad/Tobago, United States, Venezuela, Virgin Islands</dd> 
<dt>(B) PAL</dt> 
<dd>Albania, Algeria, Australia, Austria, Bahrain, Bangladesh, Belgium, Bosnia-Herzegovinia, Brunei Darussalam, Cambodia, Cameroon, Croatia, Cyprus, Denmark, Egypt, Ethiopia, Equatorial Guinea, Finland, Germany, Ghana, Gibraltar, Greenland, Iceland, India, Indonesia, Israel, Italy, Jordan, Kenya, Kuwait, Liberia, Libya, Luxembourg, Malaysa, Maldives, Malta, Nepal, Netherlands, New Zeland, Nigeria, Norway, Oman, Pakistan, Papua New Guinea, Portugal, Qatar, Sao Tome and Principe, Saudi Arabia, Seychelles, Sierra Leone, Singapore, Slovenia, Somali, Spain, Sri Lanka, Sudan, Swaziland, Sweden, Switzeland, Syria, Thailand, Tunisia, Turkey, Uganda, United Arab Emirates, Yemen</dd> 
<dt>(N) PAL</dt> 
<dd>Argentina (Combination N), Paraguay, Uruguay</dd> 
<dt>(M) PAL (525/60, 3.57MHz burst)</dt> 
<dd>Brazil</dd> 
<dt>(G) PAL</dt> 
<dd>Albania, Algeria, Austria, Bahrain, Bosnia/Herzegovinia, Cambodia, Cameroon, Croatia, Cyprus, Denmark, Egypt, Ethiopia, Equatorial Guinea, Finland, Germany, Gibraltar, Greenland, Iceland, Israel, Italy, Jordan, Kenya, Kuwait, Liberia, Libya, Luxembourg, Malaysia, Monaco, Mozambique, Netherlands, New Zealand, Norway, Oman, Pakistan, Papa New Guinea, Portugal, Qatar, Romania, Sierra Leone, Singapore, Slovenia, Somalia, Spain, Sri Lanka, Sudan, Swaziland, Sweeden, Switzerland, Syria, Thailand, Tunisia, Turkey, United Arab Emirates, Yemen, Zambia, Zimbabwe</dd> 
<dt>(D) PAL</dt> 
<dd>China, North Korea, Romania, Czech Republic</dd> 
<dt>(H) PAL</dt> 
<dd>Belgium</dd> 
<dt>(I) PAL</dt> 
<dd>Angola, Botswana, Gambia, Guinea-Bissau, Hong Kong, Ireland, Lesotho, Malawi, Nambia, Nigeria, South Africa, Tanzania, United Kingdom, Zanzibar</dd> 
<dt>(B) SECAM</dt> 
<dd>Djibouti, Greece, Iran, Iraq, Lebanon, Mali, Mauritania, Mauritus, Morocco</dd> 
<dt>(D) SECAM</dt> 
<dd>Afghanistan, Armenia, Azerbaijan, Belarus, Bulgaria, Estonia, Georgia, Hungary, Zazakhstan, Lithuania, Mongolia, Moldova, Poland, Russia, Slovak Republic, Ukraine, Vietnam</dd> 
<dt>(G) SECAM</dt> 
<dd>Greece, Iran, Iraq, Mali, Mauritus, Morocco, Saudi Arabia</dd> 
<dt>(K) SECAM</dt> 
<dd>Armenia, Azerbaijan, Bulgaria, Estonia, Georgia, Hungary, Kazakhstan, Lithuania, Madagascar, Moldova, Poland, Russia, Slovak Republic, Ukraine, Vietnam</dd> 
<dt>(K1) SECAM</dt> 
<dd>Benin, Burkina Faso, Burundi, Chad, Cape Verde, Central African Republic, Comoros, Congo, Gabon, Madagascar, Niger, Rwanda, Senegal, Togo, Zaire</dd> 
<dt>(L) SECAM</dt> 
<dd>France</dd>
</dl> <h2>Channel-&gt;Frequency Relations</h2>
<p>The Channel-&gt;Frequency relations are stored in the following hashes. The keys are the Channel names, the values are the corresponding frequency in kHz. For example, &quot;arte&quot; is channel &quot;SE6&quot; in the town in Germany I live in, so, consequently, $PAL_EUROPE{SE6} equals 140250, the frequency I have to tune my receiver.</p>

<pre>   US broadcast          %NTSC_BCAST
   US cable              %NTSC_CABLE
   US HRC                %NTSC_HRC
   JP broadcast          %NTSC_BCAST_JP
   JP cable              %NTSC_CABLE_JP
   Australia             %PAL_AUSTRALIA
   Europe                %PAL_EUROPE
   Europe East           %PAL_EUROPE_EAST
   Italy                 %PAL_ITALY
   Ireland               %PAL_IRELAND
   Newzealand            %PAL_NEWZEALAND
   CCIR frequencies      %FREQ_CCIR_I_III
                         %FREQ_CCIR_SL_SH
                         %FREQ_CCIR_H
   OIRT frequencies      %FREQ_OIRT_I_III
                         %FREQ_OIRT_SL_SH
                         %FREQ_UHF
</pre> <h2>The List of Lists</h2>
<p>The hash %CHANLIST contains name =&gt; channel-list pairs, e.g. $CHANLIST{&quot;ntsc-bcast&quot;} contains a reference to %NTSC_BCAST.</p> <h2>AUTHOR</h2>
<p>Nathan Laredo (laredo@broked.net), adapted to perl by Marc Lehmann &lt;schmorp@schmorp.de&gt;</p>
