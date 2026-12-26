<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# Changelog

Every change the LMASTER Mod makes to *Let's Make a Soccer Team!*
(PAL, SLES-54151, and from 0.9.0 the Japanese release, SLPM-66316),
listed against the original game ("vanilla").

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and version numbers follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Each change says which editions have it. **Lite** has the fixes and
restored content only; **Classic** (from 0.8.0) adds the real names,
grounds and pictures, with the original game's saves; **Full** adds the
third tier and fairer fixtures, with saves of its own; **Max** adds the
harder economy and balance changes on top of Full. (In
the 0.1.0 betas there were two editions, and the beta's "Full" was
today's Max.) A change marked *(needs extra testing)* is built and
checked with tools, but hasn't been tried in enough real games yet.
Please tell us how it goes.

## [0.12.0] - 2026-12-27

Built from LMAST-Reverse commit
[`bd9c564`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/bd9c564798cafe11836a388c74e1b5739a0d7aba).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/DOC/LMASTER_MOD.md).
Classic, Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
the same as 0.11.0.

**Matches play better, in every edition.** This version is mostly about
the 3D match. Lite and Classic get 15 match fixes: players go to a ball
lying beside them, stay onside, run through the right gaps and use both
wings. Full and Max also get 31 changes to how both teams play and how
referees behave. Classic gets the restored cut scenes, and Full gets two
changes that only Max had before.

**Lite and Classic lose one change.** In 0.11.0, computer clubs' players
tired no more than a squad on auto-rest. That changed the balance of the
game rather than fixing it, so it is now in Full and Max only. In a Lite
or Classic career, computer clubs tire over the season again, as in the
original game, so they are easier to beat in spring.

**Your saves aren't guaranteed to work in this version.** Nobody has
loaded a 0.11.0 career on 0.12.0 yet. No edition changes its save slots:
Lite and Classic still use the original game's, and Full and Max keep
their own. None of the match changes store anything in a save, so a
career in progress should carry on and simply play differently from its
next match. Back up your memory card before you load a save you care
about, and until 1.0.0 don't get too attached to an LMASTER career: a
later version may not load it.

**In PCSX2, every edition's disc has a new code (CRC).** PCSX2 sees each
one as a different game, so save states and per-game settings from
0.11.0 don't carry over, and you need the new widescreen file (see the
README). Memory card saves aren't affected.

### Added (all editions)

- **The tools, as Windows programs.** The mod editor, the save editor
  and the randomizer now come with each release as their own download,
  `LMASTER-Tools-<version>.zip`. They need no Python, only your own disc
  image. You don't need them to play the mod. *(needs extra testing)*

### Added (Classic, Full and Max)

- **A player's popularity.** The second page of a player's details shows
  how popular the players in your squad are at home and overseas. The
  original game keeps these numbers hidden. *(needs extra testing)*
- **New legends in the player editor.** 21 more real players, from Peter
  Schmeichel to Mohamed Salah, take the place of the cartoon characters
  among the 100 legends. The zip's `LEGENDS.md` lists them, all but one:
  the dragon blood runs strong in them. *(needs extra testing)*
- **Legend names with or without accents** (European disc only).
  `Romário` and `Romario` make the same player. *(needs extra testing)*

### Added (Classic and Full)

- **EU passports for players you make.** A player you build in the
  player editor, or load from *Virtua Pro Football*, now joins with an
  EU passport, so he never takes one of your non-EU places. Max leaves
  this out, to stay the harder game. *(needs extra testing)*

### Added (Classic)

- **The restored cut scenes,** which Full and Max already had. They
  include the secretary's tour of the Facilities Dept. in October of
  your first season, and an agent who remembers you. *(needs extra
  testing)*

### Added (Full and Max)

- **Referees differ.** Each match draws a referee, from very lenient to
  very strict, who shows fewer or more cards. *(needs extra testing)*

### Changed (Lite, Classic, Full and Max)

- **Unused moves repaired.** Fourteen basic moves that the original game
  never uses have been repaired so that they play properly. Eight of
  them were in 0.11.0 unrepaired, and could leave the player on the ball
  with nothing sensible to do. *(needs extra testing)*

### Changed (Full and Max)

These apply to both teams alike.

- **Passing.** Passes keep further away from opponents, and a first-time
  pass is no longer played straight at one. Long passes are aimed for a
  steady run, not a flat-out sprint, so fewer fly on to nobody. *(needs
  extra testing)*
- **On the ball.** Players no longer dribble back towards their own goal
  from the attacking third. When two players touch, the better one keeps
  or wins the ball more often. The ball bounces off a player's body half
  as hard, not as if he were a goalpost. *(needs extra testing)*
- **Shooting.** Players weigh up how many opponents are in the way.
  Power shots from close range are no longer aimed into the ground, and
  a placed shot meant to go high does. A direct free kick can go for
  either side of the goal. *(needs extra testing)*
- **Headers.** Any player can jump for the ball, where only those of 179
  cm or more could. Headers at goal are tried from further out and
  wider. *(needs extra testing)*
- **Defending.** A defender who loses his man finds him again after
  about three seconds, and a team-mate can take over when the first
  defender is beaten. An outnumbered defence holds a break up instead of
  diving in. A team defending deep keeps the right man back as cover. A
  defender who isn't running can tackle a ball in front of him. Good
  defenders react sooner near their own goal. *(needs extra testing)*
- **Pressing.** The pressing strength you set now decides how hard your
  team presses. In the original game every team pressed alike. *(needs
  extra testing)*
- **Loose balls.** A team sends its quickest man for a loose ball, and
  defenders help their goalkeeper when an opponent is near it. Players
  who read the game well move first after a kick; in the original game
  they moved last. *(needs extra testing)*
- **Offside.** A player on a run turns back at the offside line, not two
  metres past it. Nobody can be offside from a goal kick, as in the real
  rules. A forward hidden behind the wall at a long free kick steps
  clear of it. *(needs extra testing)*
- **No result decided in advance.** The original game works out a result
  before a match and adjusts players' ratings to push the score towards
  it. That push is gone. *(needs extra testing)*
- **Cards.** Players with a professional attitude are booked the least
  after a foul, not the most, and a foul too mild for a yellow card
  can't bring a straight red. *(needs extra testing)*

### Changed (Full)

Max has had both of these since 0.11.0.

- **Clubs use their attack patterns more:** they try them twice as
  often. *(needs extra testing)*
- **Fairer ratings in simulated matches,** worked out as in a 3D match.
  *(needs extra testing)*

### Changed (Max)

- **The best real players are better.** Real players are now about as
  good as the made-up greats hidden around the world. The best rise
  most, nobody's abilities fall, and 80 players get their real position.
  European disc only. *(needs extra testing)*
- **Attack patterns start in their usual places again.** In 0.11.0 they
  could also start a little deeper, which upset other moves. *(needs
  extra testing)*

### Removed (Lite and Classic)

- **The limit on computer clubs' tiredness.** Full and Max keep it.

### Fixed (Lite, Classic, Full and Max)

- **The ball.** A player goes to the ball when it lies just out of his
  reach, where he could stand, shield it or circle beside it. A short
  pass goes to a team-mate's feet when he has no room to run onto it.
  Under your most attacking order, players near goal no longer hold on
  to the ball. *(needs extra testing)*
- **Offside.** Forwards wait level with the last defender, not half a
  metre past him. Long switches of play, deep free kicks and the
  goalkeeper's long kicks no longer go to a team-mate who is offside.
  *(needs extra testing)*
- **Runs off the ball.** Teams keep making free runs after they lose the
  ball. The runs go to players whose style suits them, strikers
  included. A player whose gap is taken uses the nearer one beside it.
  Both teams support the right wing properly. *(needs extra testing)*
- **Moves.** Team moves use the right wing and the space on both sides,
  and three that could never start now can. *(needs extra testing)*
- **Set pieces and rebounds.** A short corner goes to the player it
  suits. No defender is left on the centre spot at a free kick with two
  men over the ball. Attackers follow up a lob at the right goal, and
  don't run into the goalkeeper after other shots. *(needs extra
  testing)*
- **The captain.** His leadership now steadies the team after it lets a
  goal in. In the original game it did nothing. *(needs extra testing)*
- **More than nine goals.** A 10-9 win counts as a win. The original
  game recorded it as a 9-9 draw. *(needs extra testing)*
- **Rapid improvements.** Full backs, centre backs, side midfielders and
  attacking midfielders now improve in their own position's abilities.
  The original game had them swapped. *(needs extra testing)*

### Fixed (Classic, Full and Max)

- **More varied goalkeeper kits.** Many computer clubs' goalkeepers wore
  the same few colours. They now draw from 108 colour schemes instead of
  6. *(needs extra testing)*

### Changed (Classic, Full and Max)

- **Clearer body part names in the player editor,** in English: "Waist",
  "Upper leg" and "Lower leg" instead of "waist", "Leg UP" and "Leg
  LOW".

## [0.11.0] - 2026-12-22

Built from LMAST-Reverse commit
[`3b619fa`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/3b619fa1a89256297272c9585f76f35312563a93).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/3b619fa1a89256297272c9585f76f35312563a93/DOC/LMASTER_MOD.md).
Classic, Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
the same as 0.10.0.

**The restored scenes no longer hang, and clubs play more of their
moves.** In 0.10.0, Full and Max froze on the restored scenes: the
Facilities Dept. tour in October of your first season showed the
secretary with no text, and the game hung. 0.11.0 fixes all six
scenes, and gives each a title above its window. Every edition's
computer clubs now play attack moves the original game had but never
loaded. Max gets longer 3D matches, more attack patterns and fairer
ratings in simulated matches. Full and Max's PCSX2 code (CRC) changes
on both discs, so Full and Max players need the new widescreen files
(see the README). Lite and Classic keep theirs.

**If your 0.10.0 Full or Max career is stuck on the October scene,**
load a memory card save from before that turn on the 0.11.0 disc. A
save state keeps the old disc's code, so it will hang again.

**Your saves aren't guaranteed to work in this version.** Nobody has
loaded a 0.10.0 career on 0.11.0 yet. None of this version's changes
store anything new in a save, and Lite and Classic still hold only
changes that keep a career's save as the original game has it. Back up
your memory card before you load a save you care about, and until
1.0.0 don't get too attached to an LMASTER career: a later version may
not load it.

### Added (Lite, Classic, Full and Max)

- **More varied attacks from the computer clubs.** The original game
  holds 27 alternative versions of its attack patterns and 11 basic
  moves that it never loads into a match. They now play: a computer
  club plays each of its attack patterns as the usual move or its
  alternative, and every team picks its basic moves from a wider set.
  Moves that misplay in the game's own data are left out. Basic moves
  11, 21 and 34 and alternatives 141 and 157 are seen playing normally.
  *(needs extra testing)*

### Changed (Max)

- **Longer matches** (Ohayoghurt's idea). A 3D match lasts 6 real
  minutes instead of 4, so each half is about 3 minutes. Simulated
  matches play 14 attacks in normal time instead of 9, which should give
  about half as many goals again. Extra time is unchanged.
  *(needs extra testing)*
- **Clubs use their attack patterns more.** In the original game a club
  starts about one attack pattern a match. Clubs now try their patterns
  twice as often, and each pattern may also start a little deeper on its
  own wing, so a flank move stays on its flank. Not every attack becomes
  a pattern. *(needs extra testing)*
- **Fairer ratings in simulated matches.** A simulated match now rates
  players as a 3D match does, in half points from 4.0 to 9.0, from a
  slightly lower base, so skipped matches no longer hand out inflated
  ratings. *(needs extra testing)*

### Fixed (Classic, Full and Max)

- **The Bundesliga board at the press conference.** Realism's logo
  showed on a black square at the pre-season press conference in
  Germany. Its see-through parts now keep the original picture's
  colour, so it sits on the white backdrop. *(needs extra testing)*

### Fixed (Full and Max)

- **The restored scenes play instead of hanging.** All six scenes
  restored in 0.10.0 now open their dialogue window, and each has a
  title above it (the secretary's notices show "Secretary's report").
  The October tour of the Facilities Dept. is seen playing in English
  with its title, the secretary's face and her text. The other five
  scenes, and the Japanese disc, still need checking.
  *(needs extra testing)*

## [0.10.0] - 2026-12-19

Built from LMAST-Reverse commit
[`bc45a8a`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/bc45a8a50f1bfbd938de616930a74b56e69eb9a8).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bc45a8a50f1bfbd938de616930a74b56e69eb9a8/DOC/LMASTER_MOD.md).
Classic, Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
the same as 0.9.0.

**Restored scenes, a Team Stats page and a fairer Full.** Full and Max
play six dialogue scenes that were cut from the original game. Classic,
Full and Max get a Team Stats page that shows the numbers the game
keeps hidden. Every edition now speaks of you, the club owner, as
they/them, and your defenders and midfielders learn their positions
from matches. Full gets two of Max's changes that only even out the
original game, and Max's world ranking now has to agree with your
reputation. Every edition's PCSX2 code (CRC) changes, so copy the new
widescreen files (see the README).

**Your saves aren't guaranteed to work in this version.** Nobody has
loaded a 0.9.0 career on 0.10.0 yet. Lite and Classic still hold only
changes that keep a career's save as the original game has it. Back
up your memory card before you load a save you care about, and until
1.0.0 don't get too attached to an LMASTER career: a later version may
not load it.

### Added (Lite, Classic, Full and Max)

- **The game speaks of you as they/them.** The fans, the news and the
  staff no longer call you, the club owner, he, his or Mr. In French,
  German, Italian and Spanish the lines are reworded so nothing treats
  you as a man, and on the Japanese disc the rival's letters call you
  さん like everyone else. Footballers and the other characters keep
  their own words. The new club's opening newspapers are seen in
  English; the other languages are drafts. *(needs extra testing)*

### Added (Classic, Full and Max)

- **A Team Stats page.** The Information menu gets a fifth heading, Team
  Stats, after Trophy. It shows six numbers the original game keeps
  hidden, each with a line on what it means: your club status and the
  most your status rank allows, your status rank, your club rank, your
  popularity rank and the most popularity it allows in a region, your
  world ranking points, and the difficulty. It is on the Japanese disc
  too, in Japanese. *(needs extra testing on the Japanese disc)*
- **Sponsor offers shuffled properly.** The list the game draws its
  sponsor offers from is now shuffled whole, so the same sponsors don't
  keep coming back in the same order, for main sponsors and
  sub-sponsors alike. In 0.9.0 this was part of Max's sponsor change.
  *(needs extra testing)*
- **Legend names in any case.** A legend whose name has an accented
  letter (é, ñ, ü and the like) now matches whether you type that letter
  small or as a capital. No legend in the original list has one, so for
  now this only matters for legends added later; European disc only.
  *(needs extra testing)*

### Added (Full and Max)

- **Restored scenes.** Six dialogue scenes cut from the original game
  play again, with their text in all five European languages (and the
  game's own Japanese text on the Japanese disc):
  - On the first turn of every May, the secretary says June is the
    season's last month, with its awards, results and earnings.
  - On the first turn of October in your first season, the secretary
    shows you round the Facilities Dept.
  - When two or three of your players are hurt in one match, or three
    in one training session, one notice names them all instead of one
    notice each.
  - A player agent introduces himself on his first visit only, then
    greets you as someone he has met.
  - A player back from a final his nation lost says they came so close
    to the title.
  - A player whose nation came through its qualifiers says he hopes to
    be called up for the finals.

  *(needs extra testing)*

### Changed (Lite, Classic, Full and Max)

- **The credits roll names brunchwithbren**, whose questions about how
  a player learns a position led to the position fix below.

### Changed (Full and Max)

- **Full gets two of Max's changes** that only even out the original
  game (they were Max only in 0.9.0):
  - A new club starts at the bottom of its first world ranking, instead
    of above clubs that have played for years.
  - Promoted clubs hold on better: the weakest clubs in the first
    divisions of the six best-ranked nations keep a higher club rank,
    so a promoted club is less likely to go straight back down. Your
    club and the rival keep their own rank. *(needs extra testing)*
- **The game ends after your first real season too.** Finishing last in
  the second division in 2006-07 now ends the game, as every later
  season does. In 0.9.0 a club last that season dropped into the third
  tier instead. *(needs extra testing)*

### Changed (Max)

- **Your world ranking has to agree with your reputation.** Once your
  club is ranked, the game counts it only as big as the lower of its
  reputation and its world position, so a club must be big on both.
  This now also covers the salary a player asks, the crowds, season
  tickets, the sponsors' conditions and supporters' complaints, as
  well as the scouts, the Transfer List, players who refuse you and
  the PR events' top-club bonus. In 0.9.0 a high world position alone
  was enough. *(needs extra testing)*
- **Small clubs see fewer good players on the Transfer List.** A new
  club sees players up to rank 3 in its first season, and up to rank 2
  once it is ranked near the bottom. In 0.9.0 a small club's list
  looked much as in the original game. *(needs extra testing)*

### Fixed (Lite, Classic, Full and Max)

- **Defenders and midfielders learn their position from matches.** Full
  backs, centre backs, side midfielders and attacking midfielders gained
  nothing in their position from playing it, because the game's table
  put their gain in the wrong column. *(needs extra testing)*
- **No club twice in the pre-season match list.** The list could offer
  the same club twice. Now a list may hold one club fewer instead.
  *(needs extra testing)*

### Fixed (Lite)

- **The text fixes on every screen.** In 0.9.0 Lite, some screens kept
  the original text that the text fixes had corrected elsewhere: the
  German names of the Golden Club Cup and the world club cups, the
  competition formats in French, German, Italian and Spanish, and the
  corrected AL-Hyde name. They now read the same on every screen.
  *(needs extra testing)*

### Fixed (Classic, Full and Max)

- **Bold headlines read cleanly in the modern font.** The newspaper
  headlines looked doubled, and a "!" or "." showed twice. They now draw
  as one solid bold line, on both discs. *(needs extra testing)*

## [0.9.0] - 2026-12-12

Built from LMAST-Reverse commit
[`cf4c73c`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/cf4c73c00e216b44f0f959bd5c55e7d1d8d4e740/DOC/LMASTER_MOD.md).
Classic, Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
the same as 0.8.0.

**The Japanese release, and a harder Max.** Every edition now also
comes as a patch for the Japanese disc. Max gets five new balance
changes, and an off year now costs reputation, so a bad season can
drag the next one down. Every edition gets new intro screens and the
mod's own credits after an ending. Classic, Full and Max's PCSX2 codes
(CRCs) change, so copy their new widescreen files (see the README);
Lite's stays the same.

**Your saves aren't guaranteed to work in this version.** Nobody has
loaded a 0.8.0 career on 0.9.0 yet. Lite and Classic still hold only
changes that keep a career's save as the original game has it. Back
up your memory card before you load a save you care about, and until
1.0.0 don't get too attached to an LMASTER career: a later version may
not load it.

### Added

- **The Japanese release.** Each edition (Lite, Classic, Full and Max) also
  comes as a patch for the Japanese disc, *Pro Soccer Club o Tsukurou! Europe
  Championship* (SLPM-66316, the Redump dump), in the release's `Japan` folder
  as `LMASTER-Mod-<version>-Japan-<edition>.xdelta`. There is no widescreen patch
  for it, and no legends for imported players: the Japanese game has no
  *Virtua Pro Football* import. The real names in katakana are a preview, not
  yet checked by a reader of Japanese. *(needs extra testing)*

### Added (Lite, Classic, Full and Max)

- **New intro screens.** The four screens before the title name the
  LMASTER Mod, with its logo, an Acknowledgement of Country and queer by
  design with their flags, the disclaimer, the AI usage line and the
  mod's credits. The SEGA, adidas and FIFPro lines of the original
  screens stay. The new lines are in English in every language.
- **The mod's credits after an ending.** When you win the 1st Division
  or the Champions League, the credits roll goes on after SEGA's credits
  with LMAST Reverse's contributors, special thanks and Nexxus Drako
  Multimedia's Ko-fi supporters. *(needs extra testing: the lines were
  seen through a test menu; a roll after a real ending not yet)*

### Added (Classic, Full and Max)

- **Legends for imported players** (European disc only). A *Virtua Pro
  Football* player loaded in the player editor whose name, nation and
  position match a legend's becomes that legend: he gets the legend's
  abilities, height, weight and skills, and keeps his VPF name and
  looks. The community chose how this works in a Discord poll.
  *(needs extra testing)*

### Added (Max)

- **Sponsor offers follow your world ranking.** Once your club has a
  world ranking position, it decides how big the companies offering to
  sponsor you are, for main sponsors and sub-sponsors alike. The offer
  list is also shuffled properly, so the same sponsors don't keep coming
  back in the same order. *(needs extra testing)*
- **Your world ranking opens doors.** Once your club is ranked, its
  world position stands in for its reputation when your scouts search,
  when a player decides whether to join you, for which players the
  Transfer List shows, and for the top-club bonus of PR events (the top
  105). A club high in the ranking can find stars before its reputation
  catches up. *(needs extra testing)*
- **Only the biggest clubs see the stars on the Transfer List.** The
  best free agents, the stars out of contract in the news, now show for
  the biggest clubs (world positions 1 to 83), and small clubs see fewer
  good players than before. *(needs extra testing)*
- **Promoted clubs hold on better.** The weakest clubs in the first
  divisions of the six best-ranked nations keep a higher club rank, so a
  promoted club is less likely to go straight back down. Your club and
  the rival keep their own rank. *(needs extra testing)*
- **Players can reach their full potential.** Your players can now grow
  to their full ceiling instead of stopping at 87% of it, and a rapid
  improvement can take them past it. To keep up, the top clubs play
  stronger late in a career. *(needs extra testing)*

### Changed (Classic, Full and Max)

- **A forward's badge reads FW again**, as the game's text calls the
  position everywhere. 0.8.0 drew a striker badge (ST) instead.
- **The player editor in French, German, Italian and Spanish.** Its
  labels no longer read "dummy" in those languages. The translations
  are drafts, so tell us if one reads badly or runs past its box.
  *(needs extra testing)*

### Changed (Max)

- **An off year costs reputation.** Reputation was already half as
  quick to earn. Now every loss costs twice as much as before, each year
  end takes some away, and the rival keeps its standing when yours
  falls. *(needs extra testing: the slower gains are seen; the losses,
  the year end and the rival not yet)*

### Fixed (Lite, Classic, Full and Max)

- **Leftover English in French, German, Italian and Spanish.** The
  exhibition match and custom league and cup names, the German names
  of the Golden Club Cup and the club world cups, and some Spanish
  sponsor and PR messages are translated. Every text the mod adds is now
  in all five languages, apart from the intro screens and the credits
  roll's headings, which stay English. *(needs extra testing)*

### Fixed (Classic, Full and Max)

- **A shirt number 4 on its own sits in the middle of its badge.** It
  sat right of centre in 0.8.0.

## [0.8.0] - 2026-12-08

Built from LMAST-Reverse commit
[`617c750`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/617c75039133e238900390fa60f8f27928daf4c5).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/617c75039133e238900390fa60f8f27928daf4c5/DOC/LMASTER_MOD.md).
Classic, Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
the same as 0.7.0.

> **Full and Max need a new career.** Don't load a Full or Max career
> from 0.7.0 or earlier on 0.8.0: the new sponsors, the sponsor eras
> and the lower cups' new brackets change what a career holds. It uses
> the same save slots and the game won't stop you, so delete old
> careers once you've moved on. Lite careers carry on.

**A fourth edition, Classic, and a new rule for Lite.** Classic sits
between Lite and Full: everything in Lite, plus the real names and
grounds, LMAST Realism's pictures, the modern font, club eras and the
player editor, with the original game's saves. From this version on,
Lite and Classic hold only changes that keep a career's save as the
original game has it, so their careers load on the original disc and
back. To keep that promise, the salesman's special coach fix moves out
of Lite, to Full and Max. Full and Max's PCSX2 codes (CRCs) change and
Classic has its own, so copy the new widescreen files (see the README);
Lite's stays the same.

**Your saves aren't guaranteed to work in this version.** Lite careers
should carry on, and Classic should load your original and Lite
careers, but none of this has been tried with an old save yet. Back
up your memory card before you load a save you care about, and until
1.0.0 don't get too attached to an LMASTER career: a later version may
not load it.

### Added

- **LMASTER Classic**, the fourth edition. It has everything in Lite,
  plus the real names of leagues, clubs, nations and grounds (2005-06),
  grounds of their real size with sponsor boards, LMAST Realism's
  pictures, the modern font and badges, club and sponsor eras, and the
  player editor. It leaves out the third tier, the league and cup
  schedule changes, the Special stadium at 100,000 (Camp Nou keeps its
  110,000) and the salesman's special coach. Classic careers use the
  original game's save folders, so they load on the original disc and
  back. *(needs extra testing: no Classic disc has been played yet)*

### Added (Classic, Full and Max)

- **Modern badges.** The position, staff, captain and set-piece badges
  and the shirt numbers are drawn in Roboto Condensed, in each
  language's own letters. Forwards get a striker badge (ST), and a
  player's detail page shows his main position in detail: LSB, RWB, LSM,
  RWG and so on, or FB, WB, SM or WG when he plays both sides.
  *(needs extra testing)*
- **Money up to 12 digits.** Euro and pound amounts show up to
  999,999,999,999, where the game stopped at 9,999,999,999. The money
  itself was never capped, only its display. *(needs extra testing:
  seen on the Club House screen; the other money screens not yet)*
- **Sponsor eras.** Every three seasons each sponsor's operation rating
  can move one step better or worse, a third of the sponsors each year,
  so a bargain sponsor may not stay one. The sponsor descriptions drop
  their sentence about how the company is doing. *(needs extra testing:
  the first Sponsor screen was seen; the changes over seasons not yet)*

### Added (Full and Max)

- **An Easter egg: two new sponsors.** Nexxus Drako Multimedia, a big
  company for clubs of higher status, and Nexxus Drako Gaming, a small
  one, can be offered as your sponsors, with their own logos on the kit
  and the Sponsor screen and boards at your own ground. Each gives a
  discount as your sponsor (50% as main sponsor, 30% as a sub-sponsor):
  Multimedia on an audio room, Gaming on setting up a club base in
  Oceania. *(needs extra testing)*

### Added (Max)

- **A new club starts at the foot of the world ranking**, 459th, and
  climbs from the first year end by its points. *(needs extra testing)*

### Changed (Lite, Classic, Full and Max)

- **Sponsor fees come in whole £20,000s** (€30,000s), a step the
  negotiation's Bid input can reach, so you can always offer the fee
  itself. No fee moves by more than £10,000. *(needs extra testing: seen
  for main sponsors and sub-sponsors; kit suppliers not yet)*
- **A dribble stays 3 m inside the lines**, so a throw-in's receiver no
  longer pushes the ball straight out of play. This applies to every
  dribble by both teams: a player within 3 m of a line can't run along
  it, and a run at the goal line stops a little earlier.
  *(needs extra testing)*
- **The nearest team-mate chases an overhit pass.** A pass that runs
  past its receiver is now chased by the outfield team-mate who reaches
  it first, not always by the receiver from across the pitch. This
  applies to both teams. *(needs extra testing)*

### Changed (Lite and Classic)

- **Lite and Classic are defined by your saves.** They hold only changes
  that keep a career's save as the original game has it, so a Lite or
  Classic career loads on the original disc, and an original career
  loads on them. A fix that can't keep that promise goes in Full and Max
  instead.

### Changed (Classic, Full and Max)

- **Bigger grounds show bigger sponsors.** Each ground's advert boards
  come from sponsors that suit its size, so a 100,000 ground shows the
  biggest companies and a small ground the small ones. The rival's
  BIG-BANG boards no longer appear at other clubs' grounds.
  *(needs extra testing)*
- **The adidas board is back to the original picture.** In 0.7.0, LMAST
  Realism's Nexxus Drako Multimedia board was drawn over it at every
  ground. In Full and Max that board now belongs to the Easter egg
  sponsor, at your own ground.

### Changed (Full and Max)

- **The lower cups' brackets read as trees.** The brackets of the third
  tier's cups drew as a tangle of crossing lines; the seeds now sit left
  to right, and each round has its own row. *(needs extra testing: the trees were
  seen; the rounds' own rows and the finals not yet)*

### Removed (Lite)

- **The salesman's special training coach fix** moves to Full and Max.
  The original game can't clear the boost his training sets, so a Lite
  career saved during it would keep the boost there for good. Lite keeps
  the fix for the boots and the headphones.

### Fixed (Lite, Classic, Full and Max)

- **Both sides play through balls.** In each half one club never played
  a ball in behind the defence: a bug skipped them for whichever side
  the game counts second. *(needs extra testing)*
- **Computer clubs vary their attack patterns.** A check meant to stop a
  club holding the same attack pattern twice never worked, and a club
  with too few patterns could hang the match setup. *(needs extra
  testing: one match was watched)*

## [0.7.0] - 2026-12-03

Built from LMAST-Reverse commit
[`a7c0d78`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/a7c0d78f05732489afabadb595e25e0545e401d3).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/a7c0d78f05732489afabadb595e25e0545e401d3/DOC/LMASTER_MOD.md).
Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
the same as 0.6.0.

**All three editions change.** Lite now holds every bug fix and every
restoration of cut content, and nothing else: no balance, schedule or
look changes (the title banner is its one exception). So the injury
lines move into Lite, and the national cups' new weeks move out of it,
to Full and Max. Full and Max gain the player editor and the third tier
in the Information menu. Each edition's PCSX2 code (CRC) changes, so
copy the new widescreen file (see the README).

**Your saves aren't guaranteed to work in this version.** Lite careers
should carry on, and so should Full and Max careers from 0.6.0, but
none of this has been tried with an old save yet. In a Lite career, the
national cups go back to their original weeks. Back up your memory card
before you load a save you care about, and until 1.0.0 don't get too
attached to an LMASTER career: a later version may not load it.

### Added (Full and Max)

- **The player editor.** At the start of a year, if your club has no
  edited player, the game offers to make one, as the Japanese release
  does. (The game's own rule decides when: you are in the top division,
  or past your first two seasons.) "No" to the first question builds a
  player from scratch through every screen: looks, items, name,
  nationality, position and areas. "Yes" still loads a Virtua Pro
  Football player. Naming a player after one of 100 football legends
  gives him that legend's abilities: the zip's `LEGENDS.md` lists them.
  The commentator can say his name: pick one of 2,077 spoken names, in
  ten groups. The editor's English labels are filled in; in French,
  German, Italian and Spanish many still read "dummy". *(needs extra
  testing: seen working with VPF Import off; with it on, not yet)*
- **The third tier in the Information menu.** Each nation's third tier
  is the fifth entry under Competitions, with its own badge, league
  table, top scorers, ratings, made-up records and a Match description
  of its rules. It takes the cup qualifying round's place in the list;
  the qualifying rounds still play. *(needs extra testing: the tier's
  pages were seen; a whole season, the new Match description and the
  play-off entries not yet)*

### Added (Lite, Full and Max)

- **Computer clubs no longer tire all season.** Their players' tiredness
  grew with the date, up to "Seriously fatigued" by spring, so a side
  that rested its players beat them easily late in the season. It is now
  capped, as if they rested at the game's middle auto-rest level.
  *(needs extra testing)*
- **The computer takes off its tired and injured players.** Its
  substitutions now go mainly by stamina, and a lightly injured player
  comes off first. Before, it mostly kept on its tired and knocked
  players. This also applies to your side on the auto game plan.

### Changed (Lite)

- **The "two months" and "nine months" injury lines** are now in Lite
  too. They were cut before the game came out. *(needs extra testing)*

### Changed (Full and Max)

- **Sponsors follow the world ranking.** From the second season on, a
  computer club's main sponsor comes from the tier of its place in the
  world club ranking, so a club that climbs the ranking gets bigger
  sponsors. *(needs extra testing)*
- **Bayern's keeper is Oliver Kahn**, not "Cahwan", in a new career.
  *(needs extra testing)*

### Changed (Max)

- **Computer clubs stay fresh all season.** On top of the cap above,
  their tiredness never goes past the level a side keeps when it rests
  at the first sign of tiredness. *(needs extra testing)*

### Removed (Lite)

- **The national cups' new weeks** move out of Lite, to Full and Max:
  they change the fixtures a career builds, which Lite no longer does.
  In Lite the World National Cup's final is again on the last week of
  the year.

### Fixed (Lite, Full and Max)

- **The coach's training plan matches his policy.** A coach with the
  man-marking or condition training policy made the plan of another
  policy. *(needs extra testing)*
- **Computer managers' match policy now counts.** A manager's tactic
  changes and substitutions during a match followed his team selection
  policy instead of his match policy. *(needs extra testing)*
- **A much stronger club plays like one.** A club far stronger than its
  opponent got the same tactics as the weakest clubs. *(needs extra
  testing)*
- **Three crest designs have all their layers.** Three of the club
  editor's sample crests had a broken list of layer choices.
  *(needs extra testing)*
- **The football legends' names** in the player editor's list are spelt
  right (Kohler, Sammer and Kempes were misspelt), so typing the real
  name finds them.

## [0.6.0] - 2026-11-20

Built from LMAST-Reverse commit
[`d8ab61f`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/d8ab61fc65a160979b2f988d40085a2d69ef3686).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/d8ab61fc65a160979b2f988d40085a2d69ef3686/DOC/LMASTER_MOD.md).
Full and Max's pictures are from LMAST-Realism commit
[`0f8831b`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0f8831bf8e92cb8189676f4513a98947ac7b9233),
which holds the same pictures as the commit 0.5.0 and 0.5.1 used.

**Lite is unchanged.** Full and Max gain "club eras", below.

Nothing here is written into a save, so a career from 0.5.1 should carry
on in Full and Max (not tried yet). The computer clubs' sponsors, kits
and managers will not be the ones you saw before: they are chosen again.

### Added (Full and Max)

- **Club eras: new managers.** Every computer club changes manager every
  three seasons, a third of the clubs each year, starting in the second
  season. Better clubs get better managers, and no two clubs share one.
  A new manager brings his own formations and tactics, so the club plays
  differently. Your club, the rival, the national teams and the opening
  playoffs are never touched. *(needs extra testing: seen working in a
  match against a club in its second era on a test disc; a whole season
  and the later eras not yet)*
- **Club eras: new kits.** When a club changes era, it changes kit too:
  a new kit maker (better clubs get the bigger names), new shirt and
  shorts designs from that maker, and new away colours. Every club's kit
  has numbers and emblems that show against its colours, in every era.
  *(needs extra testing: the kits were seen to look right in a match on a
  test disc; the later seasons not yet)*
- **Keeper kits for the clubs with generated kits.** The 114 clubs
  whose real kits had their sponsor printed in them (Italy, Spain, the
  Netherlands and others) now have proper keeper kits, home and away.
  *(needs extra testing: seen to look right on a test disc; not yet
  looked at in a match)*
- **Club creation starts with numbers and emblems on.** The 32 starting
  kits you can pick when you create your club show the shirt number and
  an emblem instead of starting blank. *(needs extra testing)*
- **Bigger sponsors for bigger clubs.** A club's main sponsor is now
  drawn from the sponsors that suit its size, not from all 199. The
  top clubs carry the richest sponsors. It is still drawn again each
  season. *(needs extra testing: seen on a top club, a mid-table club
  and two third-tier clubs; a whole career not yet)*
- **The third tier's clubs join in.** The clubs of the hidden third
  tier get the same managers, kits and sponsors as the other clubs.
  *(needs extra testing: seen in the first two eras)*

### Changed (Full and Max)

- **Your club and the rival keep their own sponsors.** The sponsors
  and kit makers given to computer clubs no longer reach your club, the
  rival or the versus teams.
- **Sponsor boards and sponsors are the same on every disc.** Every
  random choice in the mod now comes from one fixed seed, so two people
  who build the same edition get the same disc. The boards around each
  ground and the sponsors drawn for each club are different from
  0.5.1's, but not different from one disc to the next.

### Changed (Max)

- **Transfer fees by player rank.** The lowest-ranked players now cost
  what they did in the original game; the fees then climb with rank, up
  to £250M for the very best. In 0.5.1 the lesser players were dearer
  too. *(needs extra testing: the Post Player screen's estimates)*

## [0.5.1] - 2026-11-14

Built from LMAST-Reverse commit
[`c2cf231`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/c2cf231dc0d0fd25e3134a5c5a56411e2a1d56fd),
and LMAST-Realism commit
[`209703f`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/209703f8afc15b17f18ab47a3eeed1574ac2f8a9),
the same as 0.5.0. How the fix works is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/c2cf231dc0d0fd25e3134a5c5a56411e2a1d56fd/DOC/LMASTER_MOD.md#modern-font).

No new career needed. Lite is unchanged.

### Fixed (Full and Max)

- **Stray pixels beside letters in the modern font.** Some letters had
  specks next to them (above the "I" of Italy, after the "n" of Spain,
  around the accents on the owner-name keyboard). The font is redrawn
  with a blank margin around every letter. The specks were seen gone on
  a test disc; the other screens listed in TESTING.md still need a look.

## [0.5.0] - 2026-11-14

Built from LMAST-Reverse commit
[`35090a0`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/35090a03a799ad1dab2dc0e0997c471e56223d88).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/35090a03a799ad1dab2dc0e0997c471e56223d88/DOC/LMASTER_MOD.md).
Full and Max's pictures are from LMAST-Realism commit
[`209703f`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/209703f8afc15b17f18ab47a3eeed1574ac2f8a9).

No new career needed: nothing here changes how a career is saved, so
careers from 0.4.0 carry on, in every edition.

### Added (Lite, Full and Max)

- **A banner on the title screen** naming the mod, its version and its
  edition ("LMASTER MOD", then, say, "v0.5.0 FULL"). It takes the place
  of the "LMAST Realism Mod Version 2.0" label in the title picture, so
  each release can name itself. *(needs extra testing: seen on a Lite
  disc in English; Full, Max and the other languages not yet)*
- **An "AI use" section in the README**, and a pointer to it in
  CREDITS.md. It declares the mod **AI:X** ("AI made") on the
  [0RWX scale](https://0rwx.com/) and says who did what.

### Added (Full and Max)

- **Sponsors and kit makers for the computer clubs.** In the original
  game only your club (and the rival) show a main sponsor and a kit
  supplier on their shirts. Now every club does, drawn again each
  season, and national teams show their kit maker and no sponsor.
  The Italian, Spanish and Dutch clubs, whose real kits had their
  sponsor printed in them, get generated kits in their club colours, so
  their stripes and bands are approximate. *(needs extra testing: seen
  on Real Betis and the English, Australian and New Zealand clubs and
  England's national team; the other leagues and the seasons after the
  first not yet)*
- **A modern font.** The game's main text is drawn in Roboto Condensed
  (Apache License 2.0) instead of the original face, at the same width, so lines that fit
  before still fit. *(needs extra testing: seen on the pre-match and
  Select Hometown screens; the longest names, the news and match screens
  and the pad buttons not yet)*
- **More of LMAST Realism's pictures on the disc.** The pictures in the
  game's `CSP` picture packs, which the tools couldn't write before: the
  club facilities screens, the advertising boards and the league logos
  on the menu screens. *(needs extra testing: built, not yet seen in
  the game)*

### Fixed (Lite, Full and Max)

- **The moving advert board at the last stadium.** The board you buy for
  the moving electric boards didn't show at a level-4 ground; the
  ground's data had the boards switched off. Computer clubs' level-4
  grounds show the plain boards. *(needs extra testing)*
- **The youth academy's second comment on a candidate** said "potential"
  when it rates charisma ("almost no charisma" to "superb charisma").
  *(needs extra testing)*

## [0.4.0] - 2026-11-08

Built from LMAST-Reverse commit
[`8e45df4`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/8e45df4306a0cb1b8ee43eed582bdce9a0104916).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/8e45df4306a0cb1b8ee43eed582bdce9a0104916/DOC/LMASTER_MOD.md).
Full and Max's pictures are from LMAST-Realism commit
[`0921c0f`](https://github.com/NexxusDrakoMultimedia/LMAST-Realism/commit/0921c0fcd6c8720d3a89bdbc1993dfcb280779fc).

No new career needed: the new pictures and the widescreen change don't
touch your save, so careers from 0.3.0 carry on, in every edition.

### Added (Full and Max)

- **LMAST Realism's pictures in the game itself.** The club crests,
  competition badges, mini logos in the lists and match pictures of
  [LMAST Realism](https://github.com/NexxusDrakoMultimedia/LMAST-Realism)
  are now on the disc, so they show without PCSX2's texture replacement.
  The game keeps a crest in 16 colours, so a crest has a little less
  detail than with the pack on top of PCSX2. The licensed Italian,
  Spanish and Dutch clubs' own crests, which Realism doesn't redraw, are
  scaled down a little to leave a thin clear edge, like Realism's.
  Left out: the kits (they stay in the pack, for PCSX2), and the league
  logos on the menu screens and the opening film, which the game keeps in
  a kind of file the tools can't write yet.

### Added (Lite, Full and Max)

- **TESTING.md** in the download: what each edition still needs tested
  in PCSX2, and how to help.

### Changed (Lite, Full and Max)

- **Widescreen: the newspaper headlines stretch across the page.** The
  opening film's newspaper pages already had their pictures widened; the
  headline text on them is now widened too, instead of staying narrow.
- **Smaller widescreen patches.** Each edition's `.pnach` is now
  PCSX2's own copy of the patch with the developer comments left out:
  about 4 KB instead of 22 KB, with the same changes to the game.

## [0.3.0] - 2026-11-01

Built from LMAST-Reverse commit
[`d745fd7`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/d745fd7cb32af45a838c21a4d731bf9a55c6624d).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/d745fd7cb32af45a838c21a4d731bf9a55c6624d/DOC/LMASTER_MOD.md).

Every change in this version is a fix, in all three editions, and none
of them should break a career in progress: careers from 0.2.0 can carry
on, in every edition.

### Fixed (Lite, Full and Max)

- **Imported *Virtua Pro Football* players can't keep goal.** Every
  outfield player imported from *Virtua Pro Football* arrived with
  goalkeeping as a second position. Players imported before this
  version keep it in your save.
- **The travelling salesman's special training coach works.** The
  boost his training was meant to give was never switched on, so his
  visit only rested the squad. Now it boosts your players' attack
  patterns until his training wears off a month later, like the teamwork
  lecturer's. *(needs extra testing: the coach first comes in
  season 8)*
- **The salesman's boots and headphones do what they say.** The
  Lead-Spike Boots promised power but raised only crosses, and the
  Football Theory Headphones promised mental growth but raised kick
  strength, tackle and contact strength. The boots now raise those three,
  and the headphones raise mental abilities. *(needs extra testing)*
- **Widescreen patches:**
  - The player models in menu panels, such as the four kits on the
    Sponsor contract's "Choose new kit." step and Edit club's Result
    panel, stand in the middle of their panel instead of being cut off
    at its edge.
  - The Player details portrait on the match Tactics screen has its
    grey background edge to edge, not black on the left half.
  - The newspaper pages in a new career's opening look as they do
    without the patch.

## [0.2.0] - 2026-10-31

Built from LMAST-Reverse commit
[`390fbc9`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/390fbc9718e7e7ea11131ec320afbf6d739c9b68).
How each change works, and how it was tested, is in that commit's
[LMASTER_MOD.md](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/390fbc9718e7e7ea11131ec320afbf6d739c9b68/DOC/LMASTER_MOD.md).

> **Full and Max need a new career.** The real names and real grounds
> change the clubs' and stadiums' data, so careers from 0.1.0 may not
> work correctly on this version. Don't load them on 0.2.0, even though
> they use the same save folders (`-F`, `-M`). The game won't stop you,
> so delete them once you've moved to 0.2.0; they only work on the 0.1.0
> disc they came from. Lite saves are
> unaffected: Lite's new changes are text and match fixes only.

Since 0.1.0, the "Renew Mobile Site" PR event has been tried in a real
game: it's offered, can be booked and is reported in the month-end mail.

### Added (Full and Max)

- **Real names.** Leagues, competitions, clubs, nations and national
  teams take their real names of the 2005-06 season, in all five
  languages, where the original made them up (Highbury is Arsenal FC,
  the European League the UEFA Champions League). They match the logos
  and kits of LMAST Realism.
  - Clubs use their official names as far as the game's 18 characters
    allow (`Olympique Lyonnais`, `Eintr. Frankfurt`), and Spanish clubs
    are written without dots (`FC Barcelona`, `Real Madrid CF`).
  - International competitions carry UEFA's and FIFA's names (UEFA
    EURO, FIFA World Cup and their qualifiers), and the Standings menu's
    club ranking reads "UEFA Ranking".
  - Nations and national teams take FIFA's 2005-06 names
    (Serbia-Montenegro, Republic of Ireland, Côte d'Ivoire).
  - The news and rules texts that mention a competition are rewritten
    to match. *(the French, German, Italian and Spanish texts need extra
    testing)*
- **Real stadium names.** Every club plays at its 2005-06 ground, named
  without sponsors where the ground has another name
  (Westfalenstadion, not Signal Iduna Park).
- **Your stadium is named after you**, not your city.
- **Grounds of their real size.** Each computer club's ground holds
  about its 2005-06 capacity (within 3,000 seats), and looks the part:
  only Camp Nou gets the biggest bowl, and clubs of the same size are
  spread over different grounds, so they don't all look alike.
- **More varied sponsor boards.** Every ground's advert boards are
  drawn from all 205 sponsor logos. Small grounds repeat a few sponsors
  (three at the smallest) and grounds from 55,000 show twelve different
  ones. Your rival's ground keeps its own boards.

### Changed (Full and Max)

- **The Special stadium holds 100,000**, not 110,000, and so do the
  biggest computer clubs' grounds that share its size.
  *(needs extra testing)*

### Fixed

- **Pressing counts at every level** (Lite, Full and Max). A player's
  press tendency only ever counted as level 0 or 1 in matches, so levels
  2 to 4 pressed no harder than 1. *(needs extra testing: whether
  high-pressing sides now play differently)*
- **Game Over conditions name the right leagues** (Lite, Full and Max).
  Spain's named the Italian League B in English and German, and the
  Netherlands' named a Spanish or German league in English, French,
  German and Spanish.
- **The Spanish introduction to the leagues says 26 clubs**, not 216
  (Lite, Full and Max).
- **"AL-Hyde" is spelled "Al-Hyde"** (Lite; in Full and Max the club is
  Al-Sadd).

## [0.1.0] - 2026-10-27

The first stable release. Built from LMAST-Reverse commit
[`a3c3834`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/a3c38349e3da9e2c12b03f890194cc36d24cb66f).
This section lists every change from the original game. The beta
sections below show how 0.1.0 got here.

**Coming from 0.1.0-beta.3?**

- The beta's Full edition is now called **Max**. The new **Full** is Max
  without the harder economy and balance changes.
- Full now saves careers to its own `-F` folders. Max keeps `-M`, the
  folder beta.3's Full used, so beta.3 Full careers may load on Max (not
  tested; a new career is safest). Both now keep VS data in `-V`.
- Other Club Info now lists the third tier's clubs. The lower cups'
  brackets have their byes in the first round only, and the game's rules
  texts now describe the third tier.

### Added (Lite, Full and Max)

- **A third tier** (Full and Max). Every nation now has a third
  division, played out of sight: English League 1, French League
  Division 3, Third German League, Italian League C, Spanish League
  Division 3 and Third Dutch League. The game had them planned, with
  names and clubs, but never used them.
  - Each season only the second division's **last** club goes down, and
    the third tier's winner comes up. Your rival can go down too.
  - In your nation, the second division keeps its real size (24 clubs in
    England): two of its clubs start in the third tier instead.
  - The third tier's clubs show in Other Club Info and the world
    rankings, and play their nation's lower cup (the English League Cup
    or the Club Cups), which now starts in the first week of December.
    *(the cups need extra testing)*
  - The game's rules texts, advisor and news explain the new rules in all
    five languages, and fix a few slips in those texts along the way.
    *(needs extra testing)*
- **The "Renew Mobile Site" PR event** (Lite, Full and Max). It was on
  the disc, complete with its text, but the game always hid it. It now
  turns up from the 2010–11 season like "Renew Home Page" does.
  *(needs extra testing)*
- **The "two months" and "nine months" injury lines** (Full and Max),
  cut before release, are back, in all five languages.
  *(needs extra testing)*
- **Separate saves** (Full and Max). Full saves careers to `-F` folders
  on the memory card and Max to `-M`, so neither mixes with the original
  game's careers, or with each other's. VS data goes to `-V`, shared by
  both. *(Max's folder is tested; Full's needs extra testing)*
- **Optional widescreen patches for PCSX2** (Lite, Full and Max): matches
  in 16:9 without stretching, menus and HUD kept at their normal shape.
  *(needs extra testing)*

### Changed

- **A harsher end** (Full and Max). Finish last in the second division
  and the game is over after that one season. (In the original, it took
  finishing in the bottom two for two seasons running.)
  *(needs extra testing)*
- **Fairer league fixtures** (Full and Max). No club plays more than two
  league games in a row at home, or away. Some leagues sent a club to
  the same ground up to nine times running.
- **A harder economy** (Max only):
  - Facilities cost more to build and to keep up, and much more at the
    top: the biggest stadium costs £350M.
  - Ticket prices go up to £80 (the original stopped at £50). Crowds
    shrink as the price climbs past £50.
  - Advertising buys half as much for the money, and the budget goes up
    to £10M.
  - Late-game income is smaller: sponsor fees and TV offers above £2M
    are halved above that amount, and season-ticket demand is halved.
- **Balance changes** (Max only):
  - Long injuries (six months or more) are about twice as common, mostly
    for tired players, so squad rotation matters more.
    *(needs extra testing)*
  - Transfer fees are twice as high, up to £250M, and follow player
    quality more: lesser players cost about four times the original fee,
    and the very best reach about £246M. *(fees above £120M need extra
    testing)*
  - Club reputation rises half as fast; losses are as before.
  - A bigger fanbase sells more merchandise and brings bigger crowds and
    TV offers; a small one brings less. *(crowds and TV need extra
    testing)*
  - Merchandise stock costs more to make, so it earns smaller profits.
  - PR events cost twice as much to book.
  - Overseas bases cost twice as much to set up, invest in and keep up.
    *(needs extra testing)*
  - Training camps cost twice as much, and tours three times as much.
    *(needs extra testing)*

### Fixed (Lite, Full and Max)

- **Main sponsor negotiation is back.** You can negotiate with your main
  sponsor on the Sponsor screen again, as in the Japanese release. The
  European release switched it off.
- **The World National Cup's results can be viewed.** Its final was on
  the last week of the year, so the season ended before you could look
  at the results. Both national cups now start one week earlier.
- **Your rival's manager matches the rival's style.** Every rival club
  got the same manager whatever its style.
- **Training camps train what they say.** Each camp trained as the next
  type on the list, so a goalkeeper camp trained no goalkeeping.
- **Seven English training camps are in the right towns.** Liverpool's
  camp was in Scunthorpe, Manchester's in West London, and five more were
  in the wrong place.
- **Santiago's training camp has its description.** It showed none.
- **Canberra's training camp lists all its clubs.** Fukuoka and Kanagawa
  never appeared.
- **Drills have the right names.** Twelve drills (75–86) showed the name
  of the next drill, so "Pass training." trained shooting.
- **Season tickets sell by club status.** Every club above the lowest
  status sold season tickets as if it were small.
- **Players imported from *Virtua Pro Football* keep their best play
  styles.** They usually arrived with one style, or none.
- **PR events follow the economy as intended.** A booming economy never
  gave its bonus, and an average one took 10% off every event's chance
  of success. *(needs extra testing)*
- **Overseas popularity no longer grows ten times too fast.** A
  misplaced decimal point made it rise tenfold in a region where your
  best player from there had one particular (hidden) rank.
  *(needs extra testing: the rank and popularity are hidden in game)*
- **Going out in the European Club Cup's last 16 earns popularity.** The
  game paid clubs knocked out in the last 32 instead.
  *(needs extra testing)*
- **Long injuries can't heal as fast as light ones.** One 18-month injury
  type could start as short as a light knock. *(needs extra testing)*
- **Injuries to players aged 35 and over at full tiredness use the right
  table.** The game read past the end of its injury table for them.
  *(needs extra testing)*

## [0.1.0-beta.3] - 2026-10-27

The third testing build of 0.1.0. Built from LMAST-Reverse commit
[`ef028dc`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/ef028dc0c663878deed6c51405c4caad0d487fd3).

> **Full needs a new career.** The third tier (below) makes the save
> bigger, so Full careers from 0.1.0-beta.2 or earlier won't load on
> this version. They stay on the memory card, and still load on the
> disc they came from. Lite saves are unaffected.

### Added (Full only)

- **A third tier.** Every nation now has a third division, played out of
  sight: English League 1, French League Division 3, Third German
  League, Italian League C, Spanish League Division 3 and Third Dutch
  League. The game had them planned, with names and clubs, but never
  used them.
  - Each season only the second division's **last** club goes down, and
    the third tier's winner comes up. Your rival can go down too.
  - In your nation, the second division keeps its real size (24 clubs in
    England): two of its clubs start in the third tier instead.
  - The third tier's clubs also play their nation's lower cup (the
    English League Cup or the Club Cups), which now starts in the first
    week of December. *(needs extra testing)*
  - Known issue: Club Info's **Other Club Info** doesn't list the third
    tier's clubs yet.

### Changed (Full only)

- **A harsher end.** Finish last in the second division and the game is
  over after that one season. (In the original, it took finishing in the
  bottom two for two seasons running.) *(needs extra testing)*
- **Reputation rises half as fast.** Every gain in club status (wins,
  draws, final places, the yearly bonus) is halved; losses are as
  before. *(needs extra testing)*
- **Transfer fees follow player quality more.** Lesser players cost
  about four times the original fee, and the very best players reach
  about £246M. *(needs extra testing)*
- **Overseas bases** still cost twice as much, but no longer do twice as
  much per level: each pound now buys half as much as in the original.
  *(needs extra testing)*

### Fixed (Lite and Full)

- **Overseas popularity no longer grows ten times too fast.** A
  misplaced decimal point made it rise tenfold in a region where your
  best player from there had one particular (hidden) rank.
  *(needs extra testing: the rank and popularity are hidden in game)*
- **Going out in the European Club Cup's last 16 earns popularity.** The
  game paid clubs knocked out in the last 32 instead.
  *(needs extra testing)*

## [0.1.0-beta.2] - 2026-10-26

The second testing build of 0.1.0. Built from LMAST-Reverse commit
[`36c794a`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/36c794a3bceeecf1460f6dc1e8009f648f136491).
Saves from 0.1.0-beta.1 still load in the same edition.

Tested in PCSX2 since beta.1, on the Full edition: careers save to
Full's own memory card folder, transfer fees come out doubled, and
merchandise stock costs half its price to make. Those three no longer
need extra testing.

### Restored (Lite and Full)

- **The "Renew Mobile Site" PR event is back.** It was complete on the
  disc, with its text, but the game always hid it. It now turns up from
  the 2010–11 season like "Renew Home Page" does. *(needs extra testing)*

### Fixed (Lite and Full)

- **PR events follow the economy as intended.** A booming economy never
  gave its bonus, and an average one took 10% off every event's chance
  of success. *(needs extra testing)*

### Changed (Full only)

- **PR events cost twice as much** to book (and refund twice as much if
  cancelled). *(needs extra testing)*
- **Training camps cost twice as much, and tours three times as much.**
  A tour to a region where your club is little known now only about
  breaks even; tour income is unchanged. *(needs extra testing)*

## [0.1.0-beta.1] - 2026-10-24

The first testing release. Built from LMAST-Reverse commit
[`2678125`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/26781257a18ca9844da389b2a12666f5897c9ee0).

### Added (Lite and Full)

- **Optional widescreen patches for PCSX2**, one for each edition: matches
  in 16:9 without stretching, menus and HUD kept at their normal shape.
  The same widescreen patch as for the original game, checked to touch
  none of the code LMASTER changes. *(needs extra testing)*

### Restored (Lite and Full)

- **Main sponsor negotiation is back.** You can negotiate with your main
  sponsor on the Sponsor screen again, as in the Japanese release. The
  European release switched it off.
- **The World National Cup's results can be viewed.** Its final was on
  the last week of the year, so the season ended before you could look
  at the results. Both national cups now start one week earlier.

### Fixed (Lite and Full)

- **Your rival's manager matches the rival's style.** Every rival club
  got the same manager whatever its style.
- **Training camps train what they say.** Each camp trained as the next
  type on the list, so a goalkeeper camp trained no goalkeeping.
- **Seven English training camps are in the right towns.** Liverpool's
  camp was in Scunthorpe, Manchester's in West London, and five more were
  in the wrong place.
- **Santiago's training camp has its description.** It showed none.
- **Canberra's training camp lists all its clubs.** Fukuoka and Kanagawa
  never appeared.
- **Drills have the right names.** Twelve drills (75–86) showed the name
  of the next drill, so "Pass training." trained shooting.
- **Season tickets sell by club status.** Every club above the lowest
  status sold season tickets as if it were small, so top clubs sold far
  fewer than they should.
- **Players imported from *Virtua Pro Football* keep their best play
  styles.** They usually arrived with one style, or none.
- **Long injuries can't heal as fast as light ones.** One 18-month injury
  type could start as short as a light knock. *(needs extra testing)*
- **Injuries to players aged 35 and over at full tiredness use the right
  table.** The game read past the end of its injury table for them.
  *(needs extra testing)*

### Changed (Full only)

- **Separate saves.** The Full edition saves careers and VS data in its
  own memory card folders, so it never mixes with saves from the
  original game. See the README to bring a career over.
- **Fairer league fixtures.** No club plays more than two league games in
  a row at home, or away. Some leagues sent a club to the same ground up
  to nine times running.
- **A harder economy**:
  - Facilities cost more to build and to keep up, and much more at the
    top: the biggest stadium costs £350M.
  - Ticket prices go up to £80 (the original stopped at £50). Crowds
    shrink as the price climbs past £50.
  - Advertising buys half as much for the money, and the budget goes up
    to £10M.
  - Late-game income is smaller: sponsor fees and TV offers above £2M
    are halved above that amount, and season-ticket demand is halved.
- **Balance changes** *(needs extra testing)*:
  - Long injuries (six months or more) are about twice as common, mostly
    for tired players, so squad rotation matters more.
  - The "two months" and "nine months" injury lines, cut before release,
    are back, in all five languages.
  - Overseas bases cost twice as much and do twice as much per level.
  - Transfer fees are twice as high, up to £250M.
  - A bigger fanbase sells more merchandise and brings bigger crowds and
    TV offers. A small one brings less.
  - Merchandise stock costs more to make, so it earns smaller profits.

[Unreleased]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.12.0...HEAD
[0.12.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.1.0-beta.3...v0.1.0
[0.1.0-beta.3]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.1.0-beta.2...v0.1.0-beta.3
[0.1.0-beta.2]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/compare/v0.1.0-beta.1...v0.1.0-beta.2
[0.1.0-beta.1]: https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/releases/tag/v0.1.0-beta.1
