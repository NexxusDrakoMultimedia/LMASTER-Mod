<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Nexxus Drako Multimedia -->

# Testing the LMASTER Mod

What still needs a person playing the game in PCSX2, edition by
edition. The tools prove each patch writes the right bytes, but not that
the game does what we think with them. Anyone with the game and PCSX2
can help, and no code is needed.

This list is for **LMASTER Mod 0.12.0**, built from LMAST-Reverse commit
[`bd9c564`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/commit/bd9c564798cafe11836a388c74e1b5739a0d7aba).
Its checks come from that commit's own
[`TESTING.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/TESTING.md)
and [`TODO.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/TODO.md),
and the status column of its
[`LMASTER_MOD.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/DOC/LMASTER_MOD.md#status).
The mod's code and its full test history live there; this file picks out
what the four editions players download still need.

## How to take part

1. **Pick a check** below, in the edition you play. Each check says how
   long it takes:
   - *Short*: one match or a few screens.
   - *Season*: part of a season or more.
   - *Career*: several seasons.

   The checks marked **New in 0.12.0** matter most: few or none
   of them have been played yet. `TESTING.html` in the release zip has the same checks as a
   sheet you tick in your browser, which writes the report for you.
2. **Patch your disc** as the [README](README.md) shows. Use a separate
   memory card for testing, so a test can't touch a career you care
   about. Saves aren't guaranteed to work from one version to the next:
   back up any save you care about before loading it, and until 1.0.0
   don't get too attached to an LMASTER career.
3. **Play it** and note what you see. A screenshot (F8 in PCSX2) helps.
   For anything about numbers or computer clubs, a save state is best:
   the exact values can be read from it. Take it during a match against
   the computer club you're checking, and say which club and season it
   was.
4. **Report it**: open an
   [issue](https://github.com/NexxusDrakoMultimedia/LMASTER-Mod/issues)
   or post on the [LMAST/SFCC English Fan
   Discord](https://discord.gg/7DNrGye9TZ). "It didn't work" is a result
   too: say what showed instead. You can copy this into your report:

   ```text
   Check:      (the check's name from TESTING.md)
   Edition:    Lite / Classic / Full / Max
   Version:    0.12.0
   Disc:       European / Japanese
   Date:       YYYY-MM-DD
   Language:   English / French / German / Italian / Spanish / Japanese
   What I did:
   What I saw:
   Screenshots or save state:
   ```

A confirmed check goes into LMAST-Reverse's docs as "Tested in PCSX2",
with who saw it and the date, and comes off this list at the next
release; the CHANGELOG then drops its *(needs extra testing)* mark. If
you'd like your name in [CONTRIBUTORS.md](CONTRIBUTORS.md), tell us the
name to use.

## All four editions (Lite, Classic, Full and Max)

### New in 0.12.0

- [ ] *Short.* **Does Lite or Classic still feel like the original
      game?** (Lite and Classic only). Play a few whole matches on Lite
      or Classic, in 3D and in quick play. The match looks cleaner but
      plays at the pace and with the scores you know. Say if anything
      feels like a different game: the match fixes should only stop
      mistakes.
- [ ] *Short.* **Going to the ball.** Watch the ball when it lies beside
      a player, and short passes to a team-mate who has no room to run.
      The player goes to the ball instead of standing, shielding or
      circling beside it, and the short pass goes to feet. Under your
      most attacking order, players near goal don't hold on to the ball.
- [ ] *Short.* **Forwards and the offside line.** Watch the forwards
      while their team has the ball, then the long switches of play,
      deep free kicks and the goalkeeper's long kicks. Forwards wait
      level with the last defender, and those long balls don't go to a
      team-mate who is offside. Count the offsides in a match if you
      can.
- [ ] *Season.* **Runs off the ball.** Over a few matches, watch who
      runs forward, how often, and on which wing. Runs keep coming all
      match, strikers make them too, two players don't run into the same
      gap, and the right wing gets as much support as the left.
- [ ] *Season.* **Team moves on both wings, and the repaired moves.**
      Over a few matches, watch the set moves of both teams. Moves use
      the right wing as well as the left. No player on the ball stops
      with nothing to do, runs the wrong way or kicks it straight out.
- [ ] *Short.* **Set pieces and rebounds.** Watch the short corners, the
      free kicks with two men over the ball, and the attackers after a
      lob or a saved shot. The short corner goes to a sensible player,
      no defender is left alone on the centre spot, and attackers follow
      up at the right goal without running into the goalkeeper.
- [ ] *Short.* **The captain's leadership.** Play a match in which both
      sides let in a goal. Then start one with your captain left out.
      Save states just before and just after a goal against you help.
      The match plays on to the end as usual, and the captain's badge
      goes to the best leader who is playing. The effect itself is too
      small to see in play.
- [ ] *Career.* **Rapid improvements by position.** Save a state before
      and after the news that a full back, centre back, side midfielder
      or attacking midfielder has improved rapidly. He improves most in
      his own position's abilities: a full back in crossing, a centre
      back in tackling and marking.
- [ ] *Short.* **The tools' Windows programs.** Unzip
      LMASTER-Tools-0.12.0.zip on Windows and start each of the three
      programs. The mod editor, the save editor and the randomizer each
      open, with no Python installed.

### From earlier versions

- [ ] *Season.* **The computer clubs' new attack moves.** Since 0.11.0
      every edition loads 27 alternative attack patterns and basic moves
      the original game never used. Over a few matches against computer
      clubs, watch their set moves (a run down the wing, a one-two, a
      cross from a set position). Say if a move looks broken: the ball
      kicked straight out of play, a player who runs the wrong way or
      stands still, or a match that hangs at kick-off. Start each match
      from a memory card save, not a save state taken in a match. Basic
      moves 11, 21 and 34 and alternatives 141 and 157 are seen playing
      normally.
- [ ] *Short.* **Positions learned from matches.** Before a match, note
      the position familiarity of a full back, a centre back and an
      attacking midfielder in your line-up (or save a state). Play the
      match and look again: their own position should have grown, as it
      doesn't on the original disc. Save states before and after the
      match tell us most.
- [ ] *Season.* **The club owner as they/them, in other languages.**
      Play a few months in French, German, Italian or Spanish and say
      whether any line still treats you as a man. Look at the fans'
      comments on the Information screen, the news after a stadium is
      built or on the club's finances at a season's end, and the
      secretary's line when a player is called up. In Italian the staff
      should greet you without "Signor", and in German they should no
      longer call you "Chef". Say whether any changed line runs past its
      box. (English is seen: Nexxus's report, 0.10.0 Max, 2026-12-22.)
- [ ] *Short.* **Lite only, European disc: both text fixes together.**
      Start a new career in French, German or Spanish and open the Game
      Over conditions for Spain or the Netherlands: point 2 should name
      that nation's own second division. In French or Spanish, play to
      the press conference that introduces your new squad: the staff's
      question before it should read "tout est prêt pour" or "¿Todo
      listo para". In German, wherever the club cups are listed, the
      Golden Club Cup and the World Club Cup should have German names.
      Say whether any text is garbled or missing.
- [ ] *Career.* **The credits roll after a real ending.** Win the 1st
      Division or the Champions League and watch the roll: after SEGA's
      credits it should go on to "LMAST Reverse", the contributors,
      "LMASTER Special Thanks" and the Ko-fi supporters, then end as
      before. Say which language you played in. (The lines are seen
      through a test menu.)
- [ ] *Short.* **Leftover English in French, German, Italian and
      Spanish.** In those languages, look at the exhibition match and the
      custom league and cup names (Liga mit 4 Teams and so on), and in
      German the Golden Club Cup and the club world cups. Say if any text
      the mod adds still shows in English (the intro screens and the
      credits roll's headings stay English).
- [ ] *Short.* **A youth candidate's second comment in German.** At the
      youth academy with the game in German, a candidate's second line
      should speak of his charisma, and agree with the first. (English
      is seen.)
- [ ] *Short.* **The coach's training plan, man-marking.** Hire or keep a
      coach whose training policy is man-marking, open the Training
      screen and let the coach make the plan: it should show covering,
      pressing, speed and stamina. (The condition policy's plan is seen.)
- [ ] *Season.* **Computer managers' match policy.** Computer managers'
      changes late in a match are seen to vary from club to club. Still
      to compare: a manager who "acts boldly" should change more and take
      more players off than one who "rarely changes". Say what you
      noticed, and which clubs they were.
- [ ] *Short.* **The "two months" and "nine months" injury lines in other
      languages.** When one of your players has a long injury, his
      condition line should read "two months" or "nine months" where it
      fits, in French, German, Italian or Spanish. (English is seen.)
- [ ] *Career.* **The salesman's boots and headphones.** In a career from
      season 8, when the salesman visits: the Lead-Spike Boots should
      raise kick strength, tackle and contact strength, and the Football
      Theory Headphones the mental abilities, as their text says.
- [ ] *Season.* **PR events and the economy.** A PR event booked in a
      boom should succeed more often than in an average economy; in the
      original, a boom gave no bonus and an average economy took 10% off.
- [ ] *Short.* **The title banner on Classic and Full.** The title screen
      shows "LMASTER MOD" over the version and the edition's name in a
      navy and gold box at the top left. Seen on Max in every European
      language; look on a Classic or Full disc, which should read Classic
      or Full.
- [ ] *Career.* **The moving advert board at the last ground.** In a
      career with the moving board bought and a level-4 stadium, the
      rotating electric boards show at home games, and buying the LCD
      board replaces them; a computer club's level-4 ground shows the
      plain boards, not LCD. The board shop may also refuse the moving
      board at level 4: say what it does.

These can't easily be seen in the game, so a report is welcome if one
happens to show:

- **A side that scores ten or more** (0.12.0): the result and the table
  should show the right winner.
- **Long injuries** (the 18-month type) never start as short as a light
  knock.
- **Injuries to players aged 35 and over at full tiredness** look like
  other heavy injuries.
- **Overseas popularity** no longer jumps tenfold in one region (it
  depends on a hidden player rank).
- **A European Club Cup exit in the last 16** earns popularity (the
  points are hidden).

## Classic

### New in 0.12.0

- [ ] *Season.* **The restored scenes, and a save back on the original
      disc.** On Classic, play past the secretary's tour of the
      Facilities Dept. on the first turn of October in your first
      season. Save, then load that save on the original disc. The scene
      plays with its title, face and name, and the career loads and
      plays on on the original disc.

### From earlier versions

- [ ] *Short.* **Camp Nou on Classic** shows 110,000, as in the original
      game (Full and Max make the Special stadium 100,000).

## Classic, Full and Max

### New in 0.12.0

- [ ] *Short.* **A player's popularity.** Open the details of a player
      in your squad and go to the second page. Then look at a youth
      player and at another club's player. Under Transfer List there is
      a fifth row, "Popularity home/abroad", with two numbers. The five
      rows are evenly spaced. The youth player and the other club's
      player don't have the row.
- [ ] *Short.* **The new legends.** In the player editor, build one of
      the new legends listed in LEGENDS.md, in his nation and position
      group. Say which one. He joins with the legend's abilities,
      height, weight and skills. (Jose Chilavert is seen: Nexxus's
      report, 2026-12-27.)
- [ ] *Short.* **Legend names with and without accents** (European disc
      only). In the player editor, build a legend whose name has an
      accent (Romário), then the same one without it (Romario). Both
      come out as the legend.
- [ ] *Short.* **EU passports for players you make** (Classic and Full
      only, European disc only). On Classic or Full, load a player of a
      non-EU nation from Virtua Pro Football, and look at him in your
      squad list. A player built in the editor is seen on Full. He has
      no purple F beside him and takes none of your non-EU places. On
      Max he does, as in the original game.
- [ ] *Season.* **More varied goalkeeper kits.** Look at the opposing
      goalkeeper in your matches over part of a season. Few clubs share
      a goalkeeper kit, his number shows on it, and it stands out from
      both teams' shirts.

### From earlier versions

- [ ] *Season.* **The restored scenes.** In 0.10.0 these hung the game.
      Play from a memory card save, not a save state from an older disc.
      On the first turn of October in your first season, the secretary
      should show you round the Facilities Dept. under the title
      "Secretary's report" (seen once in English). Check that it plays
      once only, and in one other language. On the first turn of every
      May she should say that June is the season's last month, under the
      same title. Check that each scene plays with her face and name,
      that the text fits its window, and that nothing else in those
      turns goes missing.
- [ ] *Season.* **Injury notices for two or three players.** When two or
      three of your players are hurt in one match, the next turn should
      bring one notice, with a title, naming all of them, each with his
      injury and time out, instead of one notice each. Three hurt in one
      training session should bring one notice after training. One
      injured player, or four and more, should get the usual notices.
- [ ] *Career.* **The agent's return and the national team's lines.** A
      player agent's first visit should open with his introduction as
      before; from his second visit on he should greet you as someone he
      has met. A player back from a final stage his nation finished
      second in should say they came so close to the title, instead of
      "an unlucky result". A player whose nation won its qualifying group
      (back in June) or the play-off (back in November) should say they
      came through the qualifiers and he hopes to be called up for the
      finals; one whose nation came second in its group, or lost the
      play-off, should get the usual line. Each scene should have a
      title.
- [ ] *Short.* **The Bundesliga board at the press conference.** In a
      German career, play to the pre-season press conference: the
      Bundesliga logo should sit on the white backdrop, not on a black
      square. Also say whether the league logos and crests elsewhere (the
      menus, a match) look as they did in 0.10.0.
- [ ] *Season.* **Classic only: a shuffled sponsor on the original
      disc.** A Classic career saved after taking one of the offered
      sponsors should load and play on the original disc. (The offers are
      seen shuffled: Nexxus's report, 0.10.0 Max, 2026-12-22.)
- [ ] *Short.* **Legends for imported players** (European disc). You
      need a *Virtua Pro Football* save on the memory card with an edit
      player named as a legend (for example "beckenbauer"), of the
      legend's nation and in his position group (the list is in
      [LEGENDS.md](LEGENDS.md)). At a year start with no edit player in
      your club, take the offer, answer Yes to loading a VPF player and
      load him. He should join with the legend's abilities, height,
      weight and skills, and keep his VPF name and looks. Load a player
      who matches no legend too: he should come in as before. Say which
      player you loaded and what his page showed.
- [ ] *Short.* **The player editor in French, German, Italian and
      Spanish.** While in the editor, say if a label reads badly, still
      says "dummy" or runs past its box. The translations are drafts. Also
      look at the player's comments (a weak short pass, a fast sprint) in
      his profile.
- [ ] *Short.* **Modern badges in each language.** Look at the position,
      staff, captain and set-piece badges and the shirt numbers in the
      squad lists, a player's detail page and the match tactics screen,
      in French, German, Italian and Spanish: the letters should read
      right and sit inside their boxes, and the Italian TQ should read
      TQ. (English is seen.)
- [ ] *Short.* **The player editor with VPF Import on.** Set VPF Import
      to On in the game settings. With no edited player in your club, at
      a year start (week 1, July; you must be in the top division or past
      your first two seasons) the game should offer to make a player.
      Try it with and without a Virtua Pro Football save on the memory
      card: "Yes" to the editor's first question should load a VPF
      player, and "No" should build one from scratch. Play from a
      memory-card save, not a save state: a state taken in or near the
      editor glitches the player. (With VPF Import off it is tested.)
- [ ] *Short.* **The player editor's English.** While in the editor, say
      if any label reads "dummy", or runs past its box (look at
      "Commentary", and the sleeves' "Auto", "Short" and "Long").
- [ ] *Short.* **The commentator says your player's name.** Pick a
      spoken name in the editor, play a match and listen. 252 of the
      2,077 names were checked by ear; if the commentator says a name
      differently from how the list spells it, tell us both.
- [ ] *Career.* **Sponsors follow the world ranking.** Play past the end
      of your first season. Find a computer club that moved far up or
      down the world ranking (Information, All Clubs Ranking). Its main
      sponsor should now suit its new place: a club near the top carries
      a big name. A save state in a match against it lets us read the
      exact sponsor.
- [ ] *Short.* **The real names in French, German, Italian or Spanish.**
      The news and rules texts that name a competition are hand-edited
      in those languages and haven't been seen in the game.
- [ ] *Career.* **Club eras: managers.** Play a season and into the next
      two. A computer club changes manager every three seasons, a third
      of the clubs each year (the first changes come in 2007-08, 2008-09
      and 2009-10), and the new manager's formations and tactics show in
      the club's play. Your club, the rival and the national teams keep
      their own. A manager is shown nowhere in the game, so the best
      evidence is a save state taken in a match against a computer club:
      say the club and the season. A whole season also has to play with
      no freeze, and save and load once.
- [ ] *Career.* **Club eras: kits.** When a club changes era it wears a
      new kit maker's design with new away colours, the shirt and shorts
      numbers and the emblems show against the colours they sit on, and
      the supplier logo on the shirt belongs to the kit maker whose
      design it is. Check a club that hasn't changed yet as the control,
      and a club after its second or third change. Say which kits look
      wrong.
- [ ] *Short.* **The club-creation presets.** Creating a club starts from
      kits that show the shirt number and an emblem. (The generated
      clubs' keeper kits are seen.)
- [ ] *Short.* **Legend names in any case.** In the player editor, build
      a player named "BECKENBAUER" (in capitals, Germany, a defender)
      and one named "beckenbauer". Both should come out as the legend.

## Full and Max

### New in 0.12.0

- [ ] *Season.* **Referees differ.** Note the yellow and red cards of
      ten or more matches. Some matches have hardly any cards and others
      many. Say if a match gets so many that it is spoiled.
- [ ] *Season.* **Who gets booked.** Note which of your players are
      booked, and their attitude on their details page. Look at any
      straight red card. Players with a professional attitude are booked
      least, and a mild foul never brings a straight red.
- [ ] *Short.* **Passing.** Watch the long passes and the first-time
      passes in a match or two. Fewer passes go straight to an opponent,
      and long passes reach a running team-mate instead of flying on to
      nobody. (Long balls are seen looking better: Nexxus's report,
      2026-12-27.)
- [ ] *Short.* **On the ball.** Watch players dribbling in the attacking
      third, two players touching, and the ball hitting a player's body.
      Nobody runs back towards his own goal with the ball, the better
      player wins more of the duels, and the ball drops off a body
      instead of flying away.
- [ ] *Season.* **Shooting and headers.** Over a few matches, watch the
      shots from close range, the direct free kicks and the headers at
      goal. Close power shots don't go into the ground, free kicks go to
      either side, shorter players jump for the ball too, and the scores
      still look believable.
- [ ] *Season.* **Defending.** Watch defenders who have been beaten,
      breaks against an outnumbered defence, and defenders facing the
      man on the ball. A beaten defender finds his man again or a
      team-mate takes over, an outnumbered defence holds back, and a
      standing defender tackles a ball in front of him. Say if there are
      too many tackles or fouls, or if a tackle looks odd.
- [ ] *Short.* **Pressing strength.** Play one half with your pressing
      set to its weakest and one with it at its strongest. Your players
      clearly close opponents down harder and sooner at the strongest
      setting.
- [ ] *Short.* **Loose balls.** Watch the moments after a tackle, a
      rebound or a high ball into the area. The quickest man goes for
      it, defenders help their goalkeeper, two players don't keep
      swapping, and defenders and goalkeeper don't run into each other.
- [ ] *Short.* **Offside at runs and goal kicks.** Watch forwards on a
      run, the goal kicks, and a forward behind the wall at a long free
      kick. The forward turns back at the line, nobody is given offside
      from a goal kick, and the forward behind the wall steps clear of
      it.
- [ ] *Season.* **No result decided in advance.** Note the scores of
      your matches over part of a season, with how strong each opponent
      was. The better side on the day usually wins, but not every time.
      Say if results look too random or too one-sided.

### From earlier versions

- [ ] *Season.* **More attack patterns.** Over two or three matches,
      each club should start a few attack patterns a match (the original
      game: about one), from where the move's diagram on the Tactics
      screen begins. A flank move should not run the ball out of play.
      Over a season, say whether the scores and results still look
      believable.
- [ ] *Short.* **Ratings in simulated matches.** Skip a few matches and
      look at the other clubs' player ratings, and your own after a
      simulated match. Every rating should be a half point from 4.0 to
      9.0, a good player in a plain draw should get about 6.5, and the
      man of the match should still be the best rated. Say whether a
      season's averages look like those of your 3D matches.
- [ ] *Career.* **Promoted clubs hold on better** (now in Full too). Just
      after a year end, the bottom clubs of the first division of one of
      the six nations highest in the UEFA ranking should show a higher
      standing on their Information screen than on the original disc.
      Over a few seasons, note how often a promoted club goes straight
      back down.
- [ ] *Season.* **A harsher end, from your first real season.** Start a
      new career and finish 2006-07 last in a second division: the
      warning should come near the end and the game should end at the
      season's end. In 0.9.0 the club dropped into the third tier
      instead. A save state from just before the last match helps.
- [ ] *Short, then Career.* **The Easter egg sponsors.** Nexxus Drako
      Gaming may be offered to a small club, and Nexxus Drako Multimedia
      to a big one (on Max, your world position decides). When one is
      offered, check its name, description, fee, category (Game for
      Gaming, Publication for Multimedia), logo and discount line on the
      Sponsor screen. Sign it, and check the discount itself
      (Multimedia: an audio room; Gaming: setting up a club base in
      Oceania), and that the career saves and loads past a year end.
      (Gaming's logo on your kit and both boards at your ground are
      seen.)
- [ ] *Career.* **The salesman's special training coach.** In a career
      from season 8, when the coach visits: hire him, and check that his
      "worked wonders" follow-up comes, then the "has waned" message a
      month (8 turns) after it. Your players' attack patterns should be
      boosted in between.
- [ ] *Short.* **The third tier's text in French, German, Italian or
      Spanish** (the English is tested): the advisor's introduction, the
      Game Over help, the 2nd German League's rules screen and its
      season-start news.
- [ ] *Short.* **Full's own save folders.** A Full career saves to
      `BESLES-54151-F000` and its VS data to `-V000` (Max's `-M` folder
      is tested).
- [ ] *Career.* **The Special stadium late in a career**: it holds
      100,000, and fills when sold out.
- [ ] *Career.* **The third tier's clubs in the eras.** A third-tier club
      (the playoff clubs of the hidden tier) changes manager and kit
      like the rest, after its second change too.
- [ ] *Season.* **Fairer fixtures in the other rebuilt leagues.** On the
      Schedule screen, a 22-club league's home and away games alternate
      through a whole season, and so do VS's. (An English season is
      seen. A German season isn't a test: its leagues aren't among the
      rebuilt ones.)

## Max only

### New in 0.12.0

- [ ] *Career.* **The best real players** (European disc only). On a new
      Max career, look at the abilities of the most famous real players.
      If you load a 0.11.0 career instead, say so, and whether they
      changed. The best are about as good as the made-up greats hidden
      around the world, and nobody is worse than before.

### From earlier versions

- [ ] *Short, then Season.* **Longer matches.** Play a 3D match and time
      it: half-time should come after about 3 real minutes, with added
      time as usual, and the players should be no more tired at full
      time than in 0.10.0. Then play a quick match: say whether it runs
      at the same pace. Over a season, the other clubs' simulated scores
      should show about half as many goals again as the original game,
      and extra time and penalties should still work.
- [ ] *Career.* **Your world rank and your reputation together.** In the
      first season everything should be as in the original game. Once
      your club has a world position (World Ranking screen), it counts as
      only as big as the lower of its reputation and its position: a club
      with a high reputation but a low world position should find fewer
      stars through its scouts, see weaker players on the Transfer List,
      be asked lower salaries and sell fewer season tickets than it
      would without the change. (A star from the rival refuses for your
      first ten seasons whatever your rank, and so does one from a club
      with under 20 players.) A club in the top 105 with a high
      reputation should get the PR events' top-club bonus.
- [ ] *Career.* **The Transfer List for small and big clubs.** A new small
      club should see only players up to rank 3 in its first season, and
      up to rank 2 once it is ranked near the bottom. For a club among
      the biggest (world positions 1 to 83), the stars out of contract
      in the news should show on the Transfer List and can be signed.
      Expect few: a club releases one only once he is past his peak, in
      July. Say whether the list of 30 shows them often enough.
- [ ] *Season.* **An off year costs reputation.** Reputation is hidden,
      so save states tell us most: one before and one after a loss, and
      one before and one after a year end. When your club falls, the
      rival's "World-class" (or better) text on its Information screen
      should stay.
- [ ] *Career.* **Players reach their full potential.** A young player
      trained for a season or two should keep improving past where the
      original game stops him, and a rapid improvement can take an
      ability past his ceiling. Save states before and after a training
      week help. Late in a career, the top clubs should play noticeably
      stronger than on the original disc.
- [ ] *Career.* **Sponsor offers by your world rank.** In the first
      season, before your club has a world position, the offers should
      look like the original game's. After the first year end, note your
      world position (World Ranking screen) and the sponsors offered: a
      higher place should bring more of the dearer sponsors,
      sub-sponsors as well.
- [ ] *Short.* **Overseas bases**: investing in a base and its upkeep
      should cost twice as much as on the original disc (setting one up
      is seen at twice the cost). Give the figures for one region and
      level if you can, with the original game's for the same.
- [ ] *Career.* **Transfer fees above £120M.** The very best player at a
      top club can cost up to about £246M: say what the transfer screens
      show for such a fee. (The fees by rank at the low end are seen.)
- [ ] *Season.* **The fanbase's crowds and TV offers**: a big fanbase
      brings bigger crowds and TV offers than a small one, and sells
      more merchandise at the top of the scale (lower merchandise income
      for a small fanbase is tested).
- [ ] *Short.* **Tours three times as dear**: a tour to a region where
      your club is little known about breaks even. (Camps at twice the
      cost are seen.)
- [ ] *Season.* **Reputation after a season.** Your club's reputation
      grows half as fast from a league finish (a win's half is tested).
      It is hidden, and the world ranking follows points from final
      places instead, so a save state from just before and just after a
      season's end tells us most.

## The Japanese release

Patches for the Japanese release, *Pro Soccer Club o Tsukurou! Europe
Championship* (see the README's [Japanese
release](README.md#the-japanese-release)), came in 0.9.0. Each edition
makes the same changes there as on the European disc, so every check
above applies to it too. Only one has been tried in the game on the
Japanese disc so far: Full's third tier boots, starts a career, reaches
the opening playoffs with the same teams as on the European disc, and
saves and loads (Nexxus's report, 2026-11-12). The checks below are for
the Japanese disc only. They come from LMAST-Reverse at commit
[`bd9c564`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/TESTING.md#the-japanese-release).
You don't need to read Japanese for any of them except the last.

Everything new in 0.12.0 is on the Japanese disc too, except the best
real players' new levels, legend names with accents and the *Virtua Pro
Football* import. None of it has been tried there: one or two matches
and the checks above are a great help.

### From earlier versions

- [ ] *Season.* **The restored scenes (Classic, Full and Max).** In
      0.10.0 these hung the game; each now plays with a title. On the
      first turn of October in your first season, the secretary should
      show you round the Facilities Dept. (施設管理部), and on the first turn
      of May she should say June is the season's last month, each with a
      title above the window and her face and name. When two or three of
      your players are hurt in one match, one notice should name them
      all. The rest is as in the European check (the agent's return, the
      national team's lines). Look for a scene with no title, face or
      name, text cut off, or a turn that hangs. Play from a memory card
      save, not a save state made on an older disc.
- [ ] *Short.* **Team Stats (Classic, Full and Max).** Start or load a
      career and open the Information menu. A fifth heading, チームスタッツ,
      after トロフィー, should open a page with six headings and a number
      under each: club status, status rank, club rank, popularity rank,
      world ranking points and difficulty. A new club shows status rank
      8 and popularity rank 6. The text should fit the window with
      nothing cut off, and closing the page should go back to the menu.
- [ ] *Season.* **The rival calls you さん (every edition).** Play until
      the rival's first letter arrives in your mail (he writes after a
      winning run or a big signing) and say whether it opens
      「やあ<your name>さん。」 instead of くん.
- [ ] *Season.* **A career past the opening playoffs (Max).** Start a
      career, play through the playoffs into the first season and a few
      weeks of it, then save and load. Report anything that freezes,
      garbles or looks wrong, with a save state if you can.
- [ ] *Short.* **The title banner (every edition).** On the title
      screen: "LMASTER MOD" over the version and edition, in a navy and
      gold box in the sky at the top left, readable, with the logo, the
      menu and the stadium as before. Say whether the box moves or
      flashes during the opening zoom, and whether its colours look
      right.
- [ ] *Short.* **The intro screens and the credits (every edition).**
      The screens before the title should name the LMASTER Mod, in
      English, with the original SEGA logo screen kept. The credits roll
      after an ending should list LMAST-Reverse's contributors after the
      original credits.
- [ ] *Short.* **The modern font (Classic, Full and Max).** Look at the
      title menu, a few menus of a career and a match: the kana and kanji
      in the new, thinner face, the letters and numbers in Roboto
      Condensed, nothing cut off at the edge and no stray dots beside the
      letters. Say if a sign looks wrong (the euro and pound signs, the
      voiced half-width katakana). The newspaper's headlines should be
      one solid bold line, as seen on the European disc (Nexxus's
      report, 0.10.0 Max, 2026-12-22).
- [ ] *Short.* **Modern badges (Classic, Full and Max).** On a player's
      detail page and a squad list: SB, OM and CAP in the new letters, and
      the detailed position badges as on the European disc.
- [ ] *Short.* **The real names in katakana (Classic, Full and Max).**
      Look at the club names in the league table, the schedule and your
      own club, a ground's name and the competitions' names: the new
      names should show and fit, with no garbling or cut-off text.
- [ ] *Short.* **Realism's pictures (Classic, Full and Max).** The club
      crests (the club ranking, the squad screen), the match pictures and
      a ground's facilities screen should be Realism's, with no
      half-transparent logos or garbling.
- [ ] *Season.* **Club and kit eras (Classic, Full and Max).** A computer
      club's manager should differ from the original game's (a new name,
      and tactics in its squad screen or the match). In a match, a
      computer club's kit should show a sponsor and a kit maker's logo on
      the shirt; a blank sponsor is worth reporting. After a season or so,
      clubs should change to new kits.
- [ ] *Season.* **The third tier at a season's end (Full and Max).**
      Play a season to its end: one club should move each way between
      the second division and the hidden third tier, as on the European
      disc, and the third tier itself should stay hidden.
- [ ] *Season.* **The Easter egg (Full and Max).** Over a few turns on
      the Sponsor screen, Nexxus Drako Gaming should now and then be
      among the offers, with its logo and its name in Latin letters.
      Signed as main sponsor, its logo should show on the kit and on
      your ground's boards in a home match, with no other board changed.
- [ ] *Short.* **For readers of Japanese: the new text.** The katakana
      real names, the third tier's rules text, the Team Stats page and
      three lines of the restored scenes were written by Claude, and
      nobody on the project reads Japanese. Read them for spelling,
      grammar, tone and fit, and say what to change. The rules text is
      listed in LMAST-Reverse's
      [`TESTING.md`](https://github.com/NexxusDrakoMultimedia/LMAST-Reverse/blob/bd9c564798cafe11836a388c74e1b5739a0d7aba/TESTING.md#the-third-tiers-rules-text-in-japanese-in-need-of-a-checker).

## Match bugs from the original game

Any edition, or the original disc, will do: these bugs are in the
original game, and we are looking for their cause. When one happens,
pause and save a state to its own slot straight away, then note the
slot, the match and what was happening.

- **The stuck ball** (the most useful, since it lasts): a player stands
  still with the ball at his feet, or the ball sits dead in open play,
  sometimes for a whole half in quick play. Every edition has a fix for
  it since 0.12.0, so if it still happens, save the state while it is
  stuck.
- **The wrong receiver**: on a switch of play from wing to wing, the
  player chosen to receive the ball is from the wrong side of the pitch.
- **The backwards sprint**: a player with the ball in the attacking
  third turns and sprints back towards his own goal. Full and Max stop
  this since 0.12.0: if it still happens there, save a state.
- **The throw-in out of play**: a throw-in goes to the player just in
  front, who dribbles it straight out of play. Every edition stops this
  since 0.8.0 (seen in career matches): if it still happens, save a
  state.

One more thing we'd like counted, on any disc, for a planned fix:

- **Late goals.** Over 20 or more 3D or quick matches, write down the
  minute of every goal from the match's goal list, and whether the
  score was level or one goal apart just before it. The game swings
  both sides' tactics hard in a close game's last five minutes, so we
  expect far more goals from the 85th minute on, and in added time,
  than in a real league.
